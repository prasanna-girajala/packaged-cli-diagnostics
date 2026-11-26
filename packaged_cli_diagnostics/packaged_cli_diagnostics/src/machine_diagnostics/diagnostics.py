"""System checks used by the Machine Diagnostics CLI."""
from __future__ import annotations

import os
import shutil
import sys
from pathlib import Path
from typing import Any

DEVELOPER_TOOLS = ("git", "python", "pip")


def check_python_version() -> dict[str, Any]:
    version = f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"
    ok = sys.version_info >= (3, 9)
    return {
        "name": "Python version",
        "status": "PASS" if ok else "FAIL",
        "details": f"Python {version} (minimum required: 3.9)",
    }


def check_disk_space(path: str = ".") -> dict[str, Any]:
    try:
        target = Path(path).expanduser()
        if not target.exists() or not target.is_dir():
            return {
                "name": "Disk space",
                "status": "FAIL",
                "details": f"Path does not exist or is not a directory: {target}",
            }
        usage = shutil.disk_usage(target)
        free_gb = usage.free / (1024 ** 3)
        return {
            "name": "Disk space",
            "status": "PASS" if free_gb >= 1 else "WARN",
            "details": f"{free_gb:.2f} GB free at {target}",
        }
    except OSError as exc:
        return {"name": "Disk space", "status": "FAIL", "details": str(exc)}


def check_environment_variables(names: tuple[str, ...] = ("PATH",)) -> dict[str, Any]:
    missing = [name for name in names if not os.environ.get(name)]
    return {
        "name": "Environment variables",
        "status": "FAIL" if missing else "PASS",
        "details": (
            "Missing: " + ", ".join(missing)
            if missing else "Required environment variables are set: " + ", ".join(names)
        ),
    }


def check_developer_tools(tools: tuple[str, ...] = DEVELOPER_TOOLS) -> dict[str, Any]:
    missing = [tool for tool in tools if shutil.which(tool) is None]
    return {
        "name": "Developer tools",
        "status": "FAIL" if missing else "PASS",
        "details": (
            "Not found on PATH: " + ", ".join(missing)
            if missing else "Found: " + ", ".join(tools)
        ),
    }


def run_all_checks(
    disk_path: str = ".",
    required_env: tuple[str, ...] = ("PATH",),
    developer_tools: tuple[str, ...] = DEVELOPER_TOOLS,
) -> dict[str, Any]:
    """Run all checks and return a JSON-serializable report."""
    checks = [
        check_python_version(),
        check_disk_space(disk_path),
        check_environment_variables(required_env),
        check_developer_tools(developer_tools),
    ]
    failed = sum(check["status"] == "FAIL" for check in checks)
    warnings = sum(check["status"] == "WARN" for check in checks)
    return {
        "summary": {
            "total": len(checks),
            "passed": sum(check["status"] == "PASS" for check in checks),
            "warnings": warnings,
            "failed": failed,
            "overall": "FAIL" if failed else ("WARN" if warnings else "PASS"),
        },
        "checks": checks,
    }
