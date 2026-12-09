"""Native MCP HTTP entrypoint; the original stdio entrypoint remains unchanged."""
import os

from mcp.server.transport_security import TransportSecuritySettings

from server import mcp


def configure_http():
    mcp.settings.host = os.environ.get("IPASEN_HOST", "127.0.0.1")
    mcp.settings.port = int(os.environ.get("IPASEN_PORT", "8000"))
    mcp.settings.transport_security = TransportSecuritySettings(
        enable_dns_rebinding_protection=True,
        allowed_hosts=["127.0.0.1:*", "localhost:*", "[::1]:*", "ipasen:8000"],
        allowed_origins=[],
    )


if __name__ == "__main__":
    configure_http()
    mcp.run(transport="streamable-http")
