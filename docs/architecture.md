# Aletheia architecture

## The research loop

```text
Question
  -> hypothesis or candidate mechanism
  -> Coordinator specification
  -> frozen experiment or proof protocol
  -> bounded execution
  -> immutable artifacts
  -> independent validation and review
  -> scoped evidence record
  -> Coordinator decision
  -> successor question, replication, refinement, or closure of the tested scope
```

Workers finish tasks. They do not finish research programs. A goal can close
only when its declared completion criterion is met and the Coordinator records
the evidence that establishes that fact.

## Domain-neutral core and family adapters

The core owns:

- identifiers and record schemas;
- lifecycle state and authority boundaries;
- task budgets and artifact requirements;
- provenance and immutable history;
- validation and review routing; and
- evidence-tier and claim-scope semantics.

A problem-family adapter owns:

- instance generation and serialization;
- baseline and candidate solvers;
- controls and null objects;
- independent verification;
- family metrics; and
- family-specific cost models.

The core must not silently infer mathematical meaning from a family adapter's
output. The adapter supplies observations and check results; the evidence
record states what those observations justify.

## Claim profiles

### Algorithmic claims

Report runtime, memory, preprocessing, queries, success probability,
distribution, baseline, parameter scaling, and timeout treatment. A favorable
benchmark result is not a worst-case theorem.

### Conjecture and counterexample claims

Report the enumerated or sampled domain, generation procedure, seed, coverage,
and any unresolved search space. No finite search establishes universal truth.

### Proof-oriented claims

Record assumptions, quantifier order, proof obligations, intermediate lemmas,
and the checker or formal system used. A plausible derivation without a
completed verification boundary remains exploratory.

### Optimization claims

Separate feasible, incumbent, and proven-optimal outcomes. Report the solver,
termination reason, optimality certificate, gap, and resource budget.
