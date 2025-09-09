# Hello MCP Server (Python)

A minimal [Model Context Protocol (MCP)](https://modelcontextprotocol.io/) server in Python.  
Exposes tools, resources, and prompts that can be connected to MCP-enabled clients (e.g. Claude Desktop).

## 🚀 Features
- **Tool**: `add(a, b)` → returns sum
- **Resource**: `greeting://{name}` → returns “Hello, {name}! 👋”
- **Prompt**: `greet_user(name, style)` → generates a reusable greeting prompt
- **Progress Tool**: `long_task(steps)` → demonstrates progress streaming

## 📦 Installation
```powershell
git clone https://github.com/YOURUSERNAME/mcp-hello.git
cd mcp-hello
python -m venv .venv
. .venv\Scripts\Activate.ps1
pip install -r requirements.txt
