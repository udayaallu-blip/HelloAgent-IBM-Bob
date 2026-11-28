"""End-to-end MCP integration test.

Spawns mcp_server.py as a subprocess via stdio transport,
completes the MCP handshake, invokes a tool, and asserts the result.
No new dependencies — timeout via asyncio.wait_for (stdlib).
"""
import asyncio
import json

from mcp_client import get_approved_applications_by_vendor


def test_mcp_stdio_approved_applications():
    """Full stack: subprocess spawn, MCP stdio handshake, tool call, result."""
    async def _run():
        return await asyncio.wait_for(
            get_approved_applications_by_vendor("Microsoft"),
            timeout=30,
        )

    result_text = asyncio.run(_run())
    result = json.loads(result_text)
    assert result["vendor"] == "Microsoft"
    assert result["count"] == 1
    assert result["applications"] == ["HR Portal"]
