# Trip Splitter Live – MCP Server

A custom **Model Context Protocol (MCP) server** built using Python and FastMCP. This project demonstrates how to create an MCP server, expose Python functions as MCP tools, and test them using MCP Inspector.

## Tech Stack

- Python 3.13+
- FastMCP
- uv – Python package and project manager
- MCP – Model Context Protocol
- STDIO – Communication transport
- MCP Inspector – Testing and debugging
- Git and GitHub

## Prerequisites

Install the following tools before setting up the project.

| Tool | Requirement |
|---|---|
| Python | 3.13 or higher |
| uv | Latest version |
| Git | Latest version |
| Node.js | Version supported by MCP Inspector |
| npm / npx | Included with Node.js |

## 1. Install Required Tools

### Python

Download and install Python:

https://www.python.org/downloads/

Verify installation:

```
python --version
```

### uv

Install uv using PowerShell:

```
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Verify installation:

```
uv --version
```

Documentation: https://docs.astral.sh/uv/

### Git

Download Git:

https://git-scm.com/downloads

Verify installation:

```
git --version
```

### Node.js and npm

Download Node.js:

https://nodejs.org/en/download

Verify installation:

```
node --version
npm --version
npx --version
```

## 2. Clone the Repository

Clone the project:

```
git clone https://github.com/dhanushappireddy/trip-splitter-live.git
```

Navigate to the project directory:

```
cd trip-splitter-live
```

## 3. Project Structure

```text
trip-splitter-live/
│
├── src/
│   └── trip_splitter/
│       ├── __init__.py
│       └── server.py
│
├── .gitignore
├── .python-version
├── pyproject.toml
├── uv.lock
└── README.md
```

### Key Files

| File | Description |
|---|---|
| `server.py` | Contains MCP server implementation and tools |
| `pyproject.toml` | Project metadata, dependencies, and entry points |
| `uv.lock` | Locks dependency versions |
| `.python-version` | Specifies the Python version |
| `__init__.py` | Initializes the Python package |

## 4. Install Dependencies

From the project root directory, execute:

```
uv sync
```

This command creates the virtual environment and installs the project dependencies specified in `pyproject.toml` and `uv.lock`.

View installed dependencies:

```
uv tree
```

## 5. MCP Server Implementation

The MCP server is implemented in:

`src/trip_splitter/server.py`

```python
from fastmcp import FastMCP

mcp = FastMCP("My MCP Server")


@mcp.tool
def greet(name: str) -> str:
    return f"Hello, {name} use this mcp server!"


def main():
    mcp.run()


if __name__ == "__main__":
    main()
```

### Understanding the Implementation

- **FastMCP:** Creates and manages the MCP server.
- **`@mcp.tool`:** Registers a Python function as an MCP tool.
- **`greet()`:** Accepts a name and returns a greeting.
- **`main()`:** Starts the MCP server.
- **`mcp.run()`:** Runs the server using the default STDIO transport.

## 6. Run the MCP Server

The project defines an executable entry point in `pyproject.toml`:

```toml
[project.scripts]
trip-splitter = "trip_splitter.server:main"
```

Start the MCP server:

```
uv run trip-splitter
```

Alternatively, run the Python module directly:

```
uv run python -m trip_splitter.server
```

The server starts using STDIO transport and waits for communication from an MCP client.

## 7. Run MCP Inspector

### What is MCP Inspector?

MCP Inspector is a visual development and debugging tool for MCP servers.

It allows developers to:

- Connect to MCP servers.
- Discover available tools.
- Inspect tool input parameters and schemas.
- Execute tools with custom inputs.
- View tool execution responses.
- Inspect MCP resources and prompts.

### Launch MCP Inspector

From the project directory, execute:

```
npx -y @modelcontextprotocol/inspector@latest
```

Open the local URL displayed in the terminal.

### Configure the MCP Server

Select **STDIO** as the transport type.

Configure the following:

**Command:**

```text
uv
```

**Arguments:**

```text
--directory
C:\path\to\trip-splitter-live
run
trip-splitter
```

Enter each argument separately in the Inspector interface.

Replace the example project path with your actual project directory.

If required, use the full path to `uv.exe` as the command.

Click **Connect** to establish a connection with your MCP server.

### Alternative: Launch Inspector and Server Together

You can also start MCP Inspector and your server using a single command:

```
npx -y @modelcontextprotocol/inspector@latest uv --directory "C:\path\to\trip-splitter-live" run trip-splitter
```

## 8. Test MCP Tools

After connecting successfully:

1. Navigate to the **Tools** section.
2. Select the `greet` tool.
3. Provide the required input.

Example input:

```json
{
  "name": "Dhanush"
}
```

Click **Run Tool**.

Expected response:

```text
Hello, Dhanush use this mcp server!
```

This confirms that the MCP server is connected and the registered tool executes successfully.

## 9. Useful Development Commands

| Command | Description |
|---|---|
| `uv sync` | Install and synchronize dependencies |
| `uv add package-name` | Add a project dependency |
| `uv remove package-name` | Remove a project dependency |
| `uv tree` | Display project dependencies |
| `uv run trip-splitter` | Start the MCP server |
| `uv lock` | Update the dependency lockfile |
| `git status` | Check repository changes |
| `git add .` | Stage changes |
| `git commit -m "message"` | Commit changes |
| `git push origin main` | Push changes to GitHub |

## 10. References

- **GitHub Repository:** https://github.com/dhanushappireddy/trip-splitter-live
- **Model Context Protocol:** https://modelcontextprotocol.io/
- **FastMCP Documentation:** https://gofastmcp.com/
- **MCP Inspector:** https://github.com/modelcontextprotocol/inspector
- **uv Documentation:** https://docs.astral.sh/uv/
- **Python:** https://www.python.org/
- **Node.js:** https://nodejs.org/

---

## Author

**Dhanush Appireddy**

GitHub: https://github.com/dhanushappireddy
