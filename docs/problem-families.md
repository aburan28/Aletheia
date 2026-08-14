# Problem-family adapter guide

Aletheia is intentionally agnostic about whether the object under study is a
graph, formula, integer, polynomial, geometric configuration, schedule, proof,
or algorithm trace. Each family should expose the same research boundary.

```python
class Family:
    name: str
    version: str
    scaling_parameter: str

    def generate_instance(self, *, size, seed, distribution): ...
    def solve(self, instance, *, budget): ...
    def verify(self, instance, candidate): ...
    def generate_control(self, instance, *, seed): ...
```

The verifier returns a machine-readable object with at least:

```json
{
  "valid": true,
  "certificate_type": "independent-checker",
  "reason": "..."
}
```

The family must define its distributions explicitly. Recommended initial
labels are `random`, `structured`, `benchmark`, `realistic`, `planted`, and
`adversarial`, but a family may add more precise labels.

## First candidate families

The initial general-purpose evaluation suite should include several different
regimes rather than one leaderboard:

1. SAT/SMT instances with random, planted, and structured distributions;
2. graph coloring or subset-selection instances with exact small-size checks;
3. scheduling or TSP instances with feasible, incumbent, and optimality states;
4. integer or Diophantine search with independently checked witnesses; and
5. conjecture/counterexample search with explicit finite-domain boundaries.

These are test families for the research machinery, not evidence about any
mathematical conjecture until a real question is registered and reviewed.
