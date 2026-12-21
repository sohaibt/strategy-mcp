"""Backwards-compatible entry point for `uv run python server.py`."""

from strategy_mcp.server import main, mcp

__all__ = ["main", "mcp"]

if __name__ == "__main__":
    main()
