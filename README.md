# mcp-toolkit

A small Python toolkit for building MCP (Model Context Protocol) servers
and clients. Handy wrappers, schema helpers, and a few decorators our
team reaches for when prototyping agent-tool integrations.

## Install

```bash
pip install mcp-toolkit
```

## Quick start

```python
from mcp_toolkit import slugify, retry

print(slugify("Hello, World!"))  # "hello-world"

@retry(attempts=3)
def flaky():
    ...
```

## Contributing

Open a PR. Run `pytest` before you push. If you're new, read
[`CLAUDE.md`](CLAUDE.md) for our AI-assisted development setup.
