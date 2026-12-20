# MCP_Server

A Model Context Protocol (MCP) server for task management, built with Python and [FastMCP](https://github.com/jlowin/fastmcp). Exposes tools to create, list, and update todo tasks stored in a local SQLite database, with LangChain agent integration.

## Features

- `create_task` — create a new todo task with title, priority, and description
- `list_task` — list all tasks from the database
- `update_task_status` — update a task's status (`todo`, `in_progress`, `done`) by ID
- SQLite persistence via `src/mcp_server/database.py`
- MCP client example in `src/mcp_server/client.py`
- LangChain agent example in `src/mcp_server/langchain_client.py`

## Project Structure

```
MCP_Server/
├── pyproject.toml          # Project metadata and dependencies (uv)
├── uv.lock                 # Locked dependency versions
├── .mcp.json               # MCP client configuration
├── .env                    # Environment variables (ignored by git)
├── .gitignore
├── .python-version         # Python 3.13
├── src/
│   ├── mcp_server/
│   │   ├── __init__.py     # Package entry point
│   │   ├── server.py       # FastMCP server (runs on :8000/mcp)
│   │   ├── database.py     # SQLite data access layer
│   │   ├── client.py       # Direct FastMCP client examples
│   │   └── langchain_client.py  # LangChain agent examples
│   └── data/
│       └── task.db         # SQLite database (ignored by git)
└── README.md
```

## Requirements

- Python >= 3.13
- [uv](https://github.com/astral-sh/uv) (recommended)

## Installation

```bash
uv sync
```

This creates a virtual environment (`.venv`) and installs all dependencies:

- `fastmcp>=4.2.10`
- `langchain[mcp]>=1.7.0`
- `langchain-openai>=1.8.11`
- `langchain-google-genai>=4.4.3`
- `python-dotenv>=0.9.9`
- `uuid>=1.30`

## Usage

### Run the MCP server

```bash
uv run mcp-server
# or
uv run python -m src.mcp_server.server
```

The server starts on `http://127.0.0.1:8000/mcp` using streamable HTTP transport.

### MCP client configuration

`.mcp.json` configures the remote server:

```json
{
  "mcpServers": {
    "mcp_server": {
      "type": "remote",
      "url": "http://127.0.0.1:8000/mcp"
    }
  }
}
```

### Available MCP tools

| Tool | Description | Parameters |
|------|-------------|------------|
| `create_task` | Create a new todo task | `title` (str), `priority` (str, default `"medium"`), `description` (str, default `""`) |
| `update_task_status` | Update a task's status | `task_id` (str), `status` (`"todo"` \| `"in_progress"` \| `"done"`) |
| `list_task` | List all tasks | none |

### Run the example clients

Direct FastMCP client:

```bash
uv run python src/mcp_server/client.py
```

LangChain agent client:

```bash
uv run python src/mcp_server/langchain_client.py
```

Make sure the server is running before executing the clients.

## Environment

Create a `.env` file in the project root for environment variables (e.g. API keys for LangChain/Google GenAI). It is gitignored.

## License

MIT
