# Aletheia

An evidence-first research system for reproducible mathematical inquiry.

Aletheia helps researchers and agents turn open questions into bounded,
falsifiable investigations with explicit assumptions, independently checked
artifacts, reproducible experiments, and durable research history.

It is designed for questions such as:

- Does an algorithm work unusually well on a meaningful instance distribution?
- Can a heuristic be separated from a real structural effect?
- Does a conjecture survive systematic counterexample search?
- Can a computational pattern become a theorem or a checkable certificate?
- Does a proposed method improve the relevant baseline in time, memory,
  queries, preprocessing, approximation, or proof complexity?

## Principles

1. **Questions are scoped.** Every claim names its instances, distribution,
   parameters, baseline, and limitations.
2. **Experiments are frozen before execution.** Controls, metrics, budgets,
   seeds, and stopping rules are part of the experiment contract.
3. **Observations are not conclusions.** The Executor records what happened;
   independent reviewers and verifiers assess what it means.
4. **Failures are typed.** A timeout, implementation failure, invalid
   certificate, and mathematical counterexample are different outcomes.
5. **Positive results need verification.** Solves, constructions, proofs, and
   performance claims require an independent checker or a clearly stated
   evidence boundary.
6. **History is append-only.** Corrections supersede prior records; they do
   not rewrite them.

## Initial status

Aletheia is currently the general research kernel. The first release provides:

- domain-neutral research records;
- JSON schemas for questions, hypotheses, experiments, runs, evidence, and
  decisions;
- a standard-library CLI for creating and validating records;
- a problem-family interface for generators, solvers, controls, and verifiers;
- a representative catalog of hard mathematical and computational problem
  families, explicitly marked as non-exhaustive;
- a Coordinator/Idea Generator/Executor/Reviewer/Validator/Red Team contract;
  and
- a small test suite that exercises the core invariants.

The project does not yet claim any mathematical result. It is infrastructure
for producing results that can be checked.

## Quick start

```sh
PYTHONPATH=src python3 -m unittest discover -s tests -v
PYTHONPATH=src python3 -m aletheia doctor
PYTHONPATH=src python3 -m aletheia new-question \
  --title "When does a solver avoid worst-case behavior?" \
  --domain algorithms \
  --problem-type empirical-algorithm \
  --scaling-parameter input_size \
  --out research/questions/RQ-algorithms-demo.json
PYTHONPATH=src python3 -m aletheia validate \
  research/questions/RQ-algorithms-demo.json
```

The package can be installed in editable mode with:

```sh
python3 -m pip install -e .
aletheia doctor
```

## Repository layout

```text
AGENTS.md                    Operating contract and evidence rules
docs/                        Architecture and claim-boundary documentation
roles/                       Role-specific authority and deliverables
schemas/                     JSON schemas for durable records
research/                    Append-only questions, hypotheses, runs, and evidence
families/                    Problem-family adapters and local family contracts
examples/                    Small illustrative, non-evidence examples
src/aletheia/                Domain-neutral CLI and record validation
tests/                       Dependency-light contract tests
```

## What Aletheia is not

Aletheia is not an automatic theorem oracle, a benchmark leaderboard, or a
claim generator. A fast result on a convenient benchmark distribution does not
establish a worst-case theorem. A failed search does not prove that no object
exists. A timeout is not evidence against a conjecture. The record format is
intended to make those distinctions difficult to lose.
