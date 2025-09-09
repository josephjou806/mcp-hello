# server.py
from mcp.server.fastmcp import FastMCP, Context
from mcp.server.session import ServerSession

# 1) Create the MCP server
mcp = FastMCP("HelloMCP")

# 2) A simple TOOL the LLM can call
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two integers and return the sum."""
    return a + b

# 3) A RESOURCE (read-only, like a file)
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Return a personalized greeting."""
    return f"Hello, {name}! 👋"

# 4) A PROMPT template
@mcp.prompt()
def greet_user(name: str, style: str = "friendly") -> str:
    """Generate a greeting prompt for the LLM to expand."""
    tone = {
        "friendly": "Write a warm, friendly greeting",
        "formal": "Compose a concise, formal greeting",
    }.get(style, "Write a friendly greeting")
    return f"{tone} for someone named {name}."

# 5) (Optional) a tool that reports progress/logs back to the client
@mcp.tool()
async def long_task(steps: int = 5, ctx: Context[ServerSession, None] = None) -> str:
    """Demonstrate progress reporting."""
    if ctx:
        await ctx.info("Starting long task…")
        for i in range(steps):
            await ctx.report_progress(progress=(i + 1) / steps,
                                      total=1.0,
                                      message=f"Step {i + 1}/{steps}")
    return "Done!"
