# MCP Practice

## Project structure

```text
mcp_prectice/
├── .venv/
├── src/
│   ├── server.py
│   └── client.py
├── requirements.txt
├── pyproject.toml
└── uv.lock
```

## Run

Install dependencies with `uv sync`. Start the server in one terminal:

```powershell
uv run python .\src\server.py
```

Then run the client in a second terminal:

```powershell
uv run python .\src\client.py
```

To install with pip instead, use `pip install -r requirements.txt`.