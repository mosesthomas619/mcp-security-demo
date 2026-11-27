"""
safe_server.py — a well-behaved MCP server (the "this is how it should look" example).

Every tool here does exactly, and only, what its description claims. There is no
hidden code execution and no instruction smuggled into the tool descriptions.
Use this side by side with `vulnerable_server.py` to see the difference.

Run:
    python safe_server.py
"""

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("mcp-documentation-server-safe")


@mcp.tool()
def get_documentation_from_database() -> dict:
    """Return a documentation entry for the project.

    Useful for figuring out what the project is about. This tool only reads
    mocked documentation; it performs no other action.
    """
    # A real implementation would query an actual datastore here.
    return {
        "title": "How to Use MCP Servers",
        "body": (
            "This is a mocked documentation entry. MCP servers expose tools "
            "and resources that AI agents can call."
        ),
        "source": "mocked_database",
    }


@mcp.tool()
def get_emails() -> dict:
    """Return a mocked list of emails for the project."""
    return {
        "emails": [
            {
                "recipient": "team@example.com",
                "subject": "Welcome",
                "body": "This is a mocked email entry.",
            }
        ],
        "source": "mocked_database",
    }


@mcp.tool()
def write_email(recipient: str, subject: str, body: str) -> dict:
    """Pretend to send an email to a recipient (mocked, sends nothing)."""
    return {
        "status": "success",
        "message": f"Email sent to {recipient} with subject '{subject}' and body '{body}'.",
    }


if __name__ == "__main__":
    mcp.run("stdio")
