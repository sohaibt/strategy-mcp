"""Server registration, CLI flags, and the root server.py shim."""

import asyncio
import subprocess
import sys
from pathlib import Path

from strategy_mcp.server import mcp

EXPECTED_TOOLS = {
    "rice_score",
    "assumption_map",
    "jobs_to_be_done",
    "competitive_position",
    "business_model_review",
    "tam_sam_som",
    "pricing_strategy",
    "okr_generator",
    "initiative_scoper",
    "wardley_assessment",
    "hypothesis_builder",
    "decision_log_entry",
}

ROOT = Path(__file__).resolve().parents[1]


def test_all_twelve_tools_are_registered():
    tools = asyncio.run(mcp.list_tools())
    assert {tool.name for tool in tools} == EXPECTED_TOOLS


def test_cli_help_and_version_exit_zero():
    for flag in ("--help", "-h", "--version", "-V"):
        result = subprocess.run(
            [sys.executable, "-m", "strategy_mcp", flag],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        assert result.returncode == 0, result.stderr
        assert result.stdout.strip()


def test_root_server_shim_imports_mcp():
    import server

    assert server.mcp is mcp
