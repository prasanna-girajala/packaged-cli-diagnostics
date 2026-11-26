"""Command-line interface."""
import argparse
import json
import sys

from .diagnostics import run_all_checks


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="machine-diagnostics",
        description="Inspect Python, disk space, environment variables and developer tools.",
    )
    parser.add_argument("--path", default=".", help="Directory/drive to check for free disk space.")
    parser.add_argument(
        "--require-env", action="append", default=None, metavar="NAME",
        help="Environment variable that must be set (can be repeated; default: PATH).",
    )
    parser.add_argument(
        "--tool", action="append", default=None, metavar="NAME",
        help="Developer command to look for (can be repeated; default: git, python, pip).",
    )
    parser.add_argument("--json", action="store_true", help="Print machine-readable JSON.")
    return parser


def format_text(report: dict) -> str:
    summary = report["summary"]
    lines = ["MACHINE DIAGNOSTICS REPORT", "=" * 26]
    for check in report["checks"]:
        lines.append(f'[{check["status"]}] {check["name"]}: {check["details"]}')
    lines += [
        "-" * 26,
        f'Overall: {summary["overall"]}',
        f'Passed: {summary["passed"]} | Warnings: {summary["warnings"]} | Failed: {summary["failed"]}',
    ]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    report = run_all_checks(
        disk_path=args.path,
        required_env=tuple(args.require_env) if args.require_env else ("PATH",),
        developer_tools=tuple(args.tool) if args.tool else ("git", "python", "pip"),
    )
    print(json.dumps(report, indent=2) if args.json else format_text(report))
    return 1 if report["summary"]["failed"] else 0


if __name__ == "__main__":
    sys.exit(main())
