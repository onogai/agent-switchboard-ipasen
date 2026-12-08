"""Native MCP HTTP entrypoint; the original stdio entrypoint remains unchanged."""
import os

from server import mcp

if __name__ == "__main__":
    mcp.settings.host = os.environ.get("IPASEN_HOST", "127.0.0.1")
    mcp.settings.port = int(os.environ.get("IPASEN_PORT", "8000"))
    mcp.run(transport="streamable-http")
