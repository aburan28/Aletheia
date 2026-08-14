"""Domain-neutral record constructors and structural validation."""

from __future__ import annotations

from datetime import datetime, timezone
import json
from pathlib import Path
from typing import Any

from .ids import mint_id, validate_id


RECORD_DIRS = (
    "questions",
    "hypotheses",
    "experiments",
    "runs",
    "evidence",
    "decisions",
    "tasks",
)

QUESTION_TYPES = {
    "empirical-algorithm",
    "conjecture",
    "counterexample-search",
    "optimization",
    "proof-oriented",
    "construction",
    "formalization",
}

STATUSES = {
    "open",
    "proposed",
    "specified",
    "approved",
    "running",
    "analyzed",
    "replicated",
    "supported",
    "weakened",
    "rejected-scoped",
    "inconclusive",
    "superseded",
    "invalid",
}


def now_utc() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def new_question(
    *,
    title: str,
    domain: str,
    problem_type: str,
    scaling_parameter: str,
    distributions: list[str] | None = None,
    statement: str | None = None,
    area: str | None = None,
) -> dict[str, Any]:
    """Create a research-question record without writing it to disk."""

    if problem_type not in QUESTION_TYPES:
        raise ValueError(f"problem_type must be one of: {', '.join(sorted(QUESTION_TYPES))}")
    if not title.strip() or not domain.strip() or not scaling_parameter.strip():
        raise ValueError("title, domain, and scaling_parameter must be non-empty")
    return {
        "record_type": "research_question",
        "schema_version": 1,
        "id": mint_id("RQ", area or domain),
        "title": title.strip(),
        "statement": (statement or title).strip(),
        "domain": domain.strip(),
        "problem_type": problem_type,
        "scaling_parameter": scaling_parameter.strip(),
        "distributions": distributions or ["unspecified"],
        "baseline": None,
        "success_criterion": None,
        "falsification_criterion": None,
        "scope_limits": [],
        "status": "open",
        "created_at": now_utc(),
        "supersedes": None,
    }


def validate_record(record: dict[str, Any]) -> list[str]:
    """Return structural validation errors for a JSON record."""

    errors: list[str] = []
    if not isinstance(record, dict):
        return ["record must be an object"]
    required = {"record_type", "schema_version", "id", "status"}
    missing = sorted(required - record.keys())
    errors.extend(f"missing required field: {field}" for field in missing)
    if "schema_version" in record and record["schema_version"] != 1:
        errors.append("schema_version must be 1")
    if "id" in record and (not isinstance(record["id"], str) or not validate_id(record["id"])):
        errors.append("id is not a valid Aletheia identifier")
    if "status" in record and record["status"] not in STATUSES:
        errors.append(f"unknown status: {record['status']!r}")

    if record.get("record_type") == "research_question":
        for field in ("title", "statement", "domain", "problem_type", "scaling_parameter"):
            if not isinstance(record.get(field), str) or not record[field].strip():
                errors.append(f"research question field must be non-empty: {field}")
        if record.get("problem_type") not in QUESTION_TYPES:
            errors.append("research question has an unknown problem_type")
        distributions = record.get("distributions")
        if not isinstance(distributions, list) or not distributions or not all(
            isinstance(item, str) and item.strip() for item in distributions
        ):
            errors.append("distributions must be a non-empty list of strings")
        if not isinstance(record.get("scope_limits"), list):
            errors.append("scope_limits must be a list")
    return errors


def write_record(record: dict[str, Any], path: str | Path) -> Path:
    """Write a new record and refuse to overwrite an existing artifact."""

    errors = validate_record(record)
    if errors:
        raise ValueError("invalid record: " + "; ".join(errors))
    target = Path(path)
    if target.exists():
        raise FileExistsError(f"refusing to overwrite existing record: {target}")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(record, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return target


def load_record(path: str | Path) -> dict[str, Any]:
    target = Path(path)
    value = json.loads(target.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError("record JSON must contain an object")
    return value
