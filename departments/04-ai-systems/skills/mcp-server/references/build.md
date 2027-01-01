# Building

Checked on 2027-01-01 with the documentation of the [Python SDK v2](https://py.sdk.modelcontextprotocol.io/) (needs Python 3.11 or newer). In version 1, class and modules had other names. There are official libraries for TypeScript, Java, C#, Go and others too.

```python
from typing import Annotated, Literal

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from mcp.types import ToolAnnotations
from pydantic import Field

from warehouse import store            # your own code, testable without MCP

mcp = MCPServer(
    "Warehouse",
    instructions="Search an article first. Use its article_no for stock and moves.",
)

@mcp.tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
async def stock(
    article_no: Annotated[str, Field(pattern=r"^[A-Z]{2}-\d{4}$", description="From search_articles, like 'AB-1234'")],
    site: Literal["madrid", "santiago", "all"] = "all",
) -> str:
    """How many pieces of an article are there, and where.

    Use it for questions about amounts. Not for prices. State is at most 5 minutes old.
    """
    found = await store.stock(article_no, site)
    if found is None:
        raise ToolError(f"No article {article_no}. Search by name with search_articles.")
    return found.as_text()

if __name__ == "__main__":
    mcp.run()                          # stdio. For HTTP: mcp.run(transport="streamable-http")
```

- Name of the function = name of the tool, text below it = description, types = form
- Wrong form is refused before your code runs, and the model gets the reason
- `ToolError`: the model reads the text and can do it better. Other exceptions: the model only learns that it failed, the details go into your log. Good like this
- Never `return "Error: ..."`. It looks like success
- `read_only_hint` and others are **hints**, no protection
- Local (stdio): nothing with `print` to the normal output, it belongs to the protocol. Logs to the error output

## Besides tools

| | Who decides | For |
|---|---|---|
| Tools | Model | Doing, asking |
| Resources | App or user | Something to read in, with an address |
| Prompts | User | Ready beginnings |

Not each client shows all three. Tools work everywhere.

## Asking back

If the tool needs something (yes, missing value), since 2026-07-28 it answers "input needed", and the client calls again with the answer. The server no longer asks by itself. Therefore nothing may be half done before asking.

## Testing

```python
import pytest
from mcp import Client
from server import mcp

@pytest.fixture
def anyio_backend():
    return "asyncio"

@pytest.mark.anyio
async def test_unknown_article_helps():
    async with Client(mcp) as client:
        result = await client.call_tool("stock", {"article_no": "ZZ-0000"})
    assert result.is_error
    assert "search_articles" in result.content[0].text
```

In memory, without a network, and **without** the login. That needs an own test over HTTP.

By hand: `uv run mcp dev server.py` opens the Inspector.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
