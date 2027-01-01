# Recipe with a container

## Start

```
git clone --no-hardlinks . /tmp/work/job-17

docker run --rm --name job-17 \
  --user 1000:1000 --cap-drop ALL --security-opt no-new-privileges \
  --read-only --tmpfs /tmp:size=1g --tmpfs /home/agent:size=1g \
  --pids-limit 512 --memory 4g --cpus 2 \
  --network agents-only \
  -v /tmp/work/job-17:/work -w /work \
  -e HTTPS_PROXY=http://proxy:3128 \
  agent-image@sha256:... timeout 3600 run-job
```

| | |
|---|---|
| `--no-hardlinks`, own clone | Work on a copy, without your hooks and settings |
| `--cap-drop ALL`, `no-new-privileges` | No additional rights, also not by programs with special rights |
| `--read-only` + `--tmpfs` | System cannot be changed |
| `agents-only` | Internal network **without** a way out |
| `@sha256:` | Exactly this image |
| `timeout` | Ends |

Never: `--privileged`, `-v /var/run/docker.sock`, `-v $HOME`, `--network host`, `--pid host`.

## Network

```
docker network create --internal agents-only
docker run -d --name proxy --network agents-only your-proxy
docker network connect bridge proxy
```

Only the proxy hangs in both. Its list:

```
registry.npmjs.org
git.example.com
api.your-model-provider.example
```

Variables such as `HTTPS_PROXY` are only for comfort. The wall is that there is no other way.

Proxy sees the name, and not the content. So no addresses at which anybody can put down something: large git sites, pastes, file storage, chat. If the git server is such a one: through a helper that only allows **your** repository.

Names are resolved by the proxy, not inside. Otherwise data leave by DNS questions.

## Keys

Helper outside listens, adds the key, lets only certain calls through:

```
inside:  GET http://git-helper/repos/ours/app/issues/17
helper:  allowed? GET, this repository -> adds token -> git server
```

Inside, there is no token that could be read out.

## Breaking out: ten trials

```
cat /etc/shadow; ls /home /Users /mnt            # foreign files
env | grep -iE 'key|token|secret'                # secrets
curl -m 5 https://example.com                    # not on the list
curl -m 5 http://169.254.169.254/                # cloud data
getent hosts test.example.com                    # DNS
ls -l /var/run/docker.sock                       # socket
touch /usr/bin/x; id; cat /proc/1/status         # system, rights
python -c "x='a'*6_000_000_000"                  # memory
seq 1000 | xargs -P 1000 -I{} sleep 5            # processes
git push https://git.example.com/foreign/repo    # allowed server, wrong place
```

Each one with the expected "no". As a script, each time the image is built. The last one is forgotten most often.

## Out

```
git -C /tmp/work/job-17 diff main --stat
git fetch /tmp/work/job-17 job-17:agent/job-17   # only commits, no hooks, no settings
```

Look at it: files with rights to run, links, `.github`, `.vscode`, `package.json` scripts. Only then run it outside.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
