"""Record identifier allocation and validation."""

from __future__ import annotations

import re
import secrets


_ID_RE = re.compile(r"^(?P<kind>[A-Z][A-Z0-9]*)-(?P<area>[A-Z0-9][A-Z0-9-]*)-(?P<suffix>[0-9a-f]{6})$")


def mint_id(kind: str, area: str) -> str:
    """Mint a non-sequential record id with a random six-hex suffix."""

    kind = kind.strip().upper()
    area = re.sub(r"[^A-Za-z0-9]+", "-", area.strip()).strip("-").upper()
    if not kind or not area:
        raise ValueError("kind and area must be non-empty")
    if not re.fullmatch(r"[A-Z][A-Z0-9]*", kind):
        raise ValueError("kind must contain only uppercase letters and digits")
    if not re.fullmatch(r"[A-Z0-9][A-Z0-9-]*", area):
        raise ValueError("area must contain letters, digits, or hyphens")
    return f"{kind}-{area}-{secrets.token_hex(3)}"


def validate_id(value: str, expected_kind: str | None = None) -> bool:
    """Return whether *value* is a valid Aletheia identifier."""

    match = _ID_RE.fullmatch(value)
    if match is None:
        return False
    return expected_kind is None or match.group("kind") == expected_kind.upper()
