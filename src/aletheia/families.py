"""Problem-family adapter contracts.

The core system knows how to preserve research records. A family adapter knows
how to generate, solve, control, and verify instances of a particular problem.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable, Protocol


class ProblemFamily(Protocol):
    name: str
    version: str
    scaling_parameter: str

    def generate_instance(self, *, size: int, seed: int, distribution: str) -> Any:
        ...

    def solve(self, instance: Any, *, budget: dict[str, Any]) -> Any:
        ...

    def verify(self, instance: Any, candidate: Any) -> dict[str, Any]:
        ...

    def generate_control(self, instance: Any, *, seed: int) -> Any:
        ...


@dataclass(frozen=True)
class FamilySpec:
    """A serializable declaration of a problem-family boundary."""

    name: str
    version: str
    scaling_parameter: str
    distributions: tuple[str, ...]
    required_artifacts: tuple[str, ...] = ("instance.json", "result.json", "verification.json")


def check_family_result(verification: dict[str, Any]) -> None:
    """Fail closed when an adapter does not return a checkable verdict."""

    if not isinstance(verification, dict):
        raise ValueError("family verification must be an object")
    if verification.get("valid") is not True:
        reason = verification.get("reason", "no reason supplied")
        raise ValueError(f"candidate did not pass family verification: {reason}")
