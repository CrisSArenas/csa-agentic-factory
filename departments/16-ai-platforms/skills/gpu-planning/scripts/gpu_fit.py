#!/usr/bin/env python3
# Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
# Part of CSA Agentic Factory: https://github.com/CrisSArenas/csa-agentic-factory
"""Does a language model fit on a GPU, and for how many users? It only calculates.

    python3 gpu_fit.py --config config.json --params 8 --bits 8 --gpu-gb 24 --context 8192 --users 16
    python3 gpu_fit.py --params 24 --layers 40 --kv-heads 8 --head-size 128 --gpu-gb 80 --context 6500 --users 12

config.json is the one from the model page. --params is the number of parameters in billions.
--context is the number of tokens for one user: input and answer together.
It is an estimate. Sliding windows, hybrid layers and special caches need less. Always measure before you pay.

Exit codes: 0 fits, 1 does not fit, 2 could not run.
"""
import argparse
import json
import math
import sys

GB = 1e9
BYTES = {16: 2.0, 8: 1.0, 4: 0.55}


def from_config(path):
    """Read layers, KV heads and the size of a head from config.json."""
    with open(path, encoding="utf-8-sig") as file:
        config = json.load(file)
    config = {**config, **(config.get("text_config") or {})}
    try:
        heads = config["num_attention_heads"]
        return {"layers": config["num_hidden_layers"], "kv_heads": config.get("num_key_value_heads") or heads,
                "head_size": config.get("head_dim") or config["hidden_size"] // heads, "longest": config.get("max_position_embeddings"),
                "special": "kv_lora_rank" in config}
    except (KeyError, TypeError) as error:
        raise ValueError(f"config.json has no {error}. Give --layers, --kv-heads and --head-size") from None


def kv_bytes(layers, kv_heads, head_size, kv_bits=16):
    """Bytes that one token of one user needs: a key and a value in each layer."""
    return 2 * layers * kv_heads * head_size * kv_bits / 8


def plan(params, bits, token_bytes, context, users, gpu_gb, gpus=1, share=0.9, extra_gb=2.0):
    weights = params * 1e9 * BYTES[bits] / GB
    room = gpu_gb * gpus * share - weights - extra_gb * gpus
    return {"weights": weights, "kv": users * context * token_bytes / GB, "room": room, "most_users": max(0, math.floor(room * GB / (context * token_bytes) + 1e-9))}


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--config")
    parser.add_argument("--params", type=float, required=True, help="parameters in billions")
    parser.add_argument("--bits", type=int, choices=sorted(BYTES), default=16)
    parser.add_argument("--kv-bits", type=int, choices=(8, 16), default=16)
    parser.add_argument("--gpu-gb", type=float, required=True, help="memory of one card")
    parser.add_argument("--gpus", type=int, default=1)
    parser.add_argument("--context", type=int, default=8192)
    parser.add_argument("--users", type=int, default=1, help="at the same time")
    parser.add_argument("--layers", type=int)
    parser.add_argument("--kv-heads", type=int)
    parser.add_argument("--head-size", type=int)
    args = parser.parse_args()
    if min(args.params, args.gpu_gb, args.gpus, args.context, args.users) <= 0:
        parser.error("all numbers must be above 0")
    try:
        shape = from_config(args.config) if args.config else {}
    except (OSError, ValueError) as error:
        print(f"Could not run: {error}", file=sys.stderr)
        return 2
    for name in ("layers", "kv_heads", "head_size"):
        shape[name] = getattr(args, name) or shape.get(name)
        if not shape[name]:
            print(f"Could not run: --{name.replace('_', '-')} or --config is missing", file=sys.stderr)
            return 2
    token = kv_bytes(shape["layers"], shape["kv_heads"], shape["head_size"], args.kv_bits)
    result = plan(args.params, args.bits, token, args.context, args.users, args.gpu_gb, args.gpus)
    print(f"weights       {result['weights']:8.1f} GB   {args.params:g} billion at {args.bits} bit")
    print(f"conversation  {result['kv']:8.1f} GB   {args.users} users x {args.context:,} tokens x {token / 1e6:.3f} MB")
    print(f"cards         {args.gpu_gb * args.gpus:8.1f} GB   {args.gpus} x {args.gpu_gb:g}, 90% of it is used, 2 GB for each card are kept for the program")
    fits = result["kv"] <= result["room"]
    if result["room"] <= 0:
        print("result        does not fit. The weights alone are too large")
    else:
        print(f"result        {'fits' if fits else 'does not fit'}. Room for {result['most_users']} users at this length")
    if shape.get("longest") and args.context > shape["longest"]:
        print(f"careful       the model was made for at most {shape['longest']:,} tokens")
    if shape.get("special"):
        print("careful       this model stores conversations in a compressed form and needs much less than shown")
    if args.gpus > 1 and shape["kv_heads"] % args.gpus:
        print(f"careful       {shape['kv_heads']} KV heads cannot be shared evenly by {args.gpus} cards")
    return 0 if fits and result["room"] > 0 else 1


if __name__ == "__main__":
    sys.exit(main())
