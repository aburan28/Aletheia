"""Command-line entry point for the Aletheia foundation."""

from __future__ import annotations

import argparse
from pathlib import Path
import sys

from . import __version__
from .records import RECORD_DIRS, load_record, new_question, validate_record, write_record


def _repo_root() -> Path:
    return Path.cwd()


def cmd_doctor(args: argparse.Namespace) -> int:
    root = Path(args.path).resolve()
    required = [root / "README.md", root / "AGENTS.md", root / "schemas", root / "research", root / "src"]
    missing = [str(path.relative_to(root)) for path in required if not path.exists()]
    if missing:
        print("Aletheia doctor: FAIL")
        print("missing: " + ", ".join(missing))
        return 1
    print(f"Aletheia doctor: OK (v{__version__})")
    print(f"root: {root}")
    print("record directories: " + ", ".join(RECORD_DIRS))
    return 0


def cmd_new_question(args: argparse.Namespace) -> int:
    try:
        record = new_question(
            title=args.title,
            statement=args.statement,
            domain=args.domain,
            problem_type=args.problem_type,
            scaling_parameter=args.scaling_parameter,
            distributions=args.distribution,
            area=args.area,
        )
        target = write_record(record, args.out)
    except (ValueError, FileExistsError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print(target)
    print(record["id"])
    return 0


def cmd_validate(args: argparse.Namespace) -> int:
    try:
        record = load_record(args.path)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    errors = validate_record(record)
    if errors:
        print("INVALID")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"VALID {record['id']}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="aletheia", description=__doc__)
    parser.add_argument("--version", action="version", version=__version__)
    subparsers = parser.add_subparsers(dest="command", required=True)

    doctor = subparsers.add_parser("doctor", help="check the repository foundation")
    doctor.add_argument("--path", default=".")
    doctor.set_defaults(func=cmd_doctor)

    question = subparsers.add_parser("new-question", help="create a research-question record")
    question.add_argument("--title", required=True)
    question.add_argument("--statement")
    question.add_argument("--domain", required=True)
    question.add_argument("--problem-type", required=True)
    question.add_argument("--scaling-parameter", required=True)
    question.add_argument("--distribution", action="append")
    question.add_argument("--area")
    question.add_argument("--out", required=True, type=Path)
    question.set_defaults(func=cmd_new_question)

    validate = subparsers.add_parser("validate", help="validate a JSON research record")
    validate.add_argument("path", type=Path)
    validate.set_defaults(func=cmd_validate)
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
