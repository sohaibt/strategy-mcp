"""strategy-mcp — Product strategy frameworks as MCP tools.

Built by Sohaib Thiab (sohaibthiab.me)
"""

from __future__ import annotations

import sys
from importlib.metadata import PackageNotFoundError, version

from strategy_mcp.app import mcp

# Import and register tools from each module.
# Each module defines functions decorated with @mcp.tool — importing them
# is enough to register them with the server.
import strategy_mcp.tools.prioritization  # noqa: F401, E402 — RICE score
import strategy_mcp.tools.discovery  # noqa: F401, E402 — Assumption map, JTBD
import strategy_mcp.tools.positioning  # noqa: F401, E402 — Competitive positioning
import strategy_mcp.tools.business_model  # noqa: F401, E402 — BMC review, TAM/SAM/SOM, Pricing strategy
import strategy_mcp.tools.execution  # noqa: F401, E402 — OKR generator, Initiative scoper
import strategy_mcp.tools.advanced  # noqa: F401, E402 — Wardley assessment, Hypothesis builder
import strategy_mcp.tools.governance  # noqa: F401, E402 — Decision log

HELP = """strategy-mcp — product strategy frameworks as MCP tools

Usage:
  strategy-mcp           Run the MCP server on stdio
  strategy-mcp --help    Show this help
  strategy-mcp --version Show the package version
"""


def _package_version() -> str:
    try:
        return version("strategy-mcp")
    except PackageNotFoundError:
        return "0.1.0"


def main() -> None:
    args = sys.argv[1:]
    if args and args[0] in ("-h", "--help"):
        print(HELP, end="")
        return
    if args and args[0] in ("-V", "--version"):
        print(f"strategy-mcp {_package_version()}")
        return
    mcp.run()


if __name__ == "__main__":
    main()
