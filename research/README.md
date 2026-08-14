# Research records

This directory is the durable research ledger. Records are append-only and
should be written in JSON for the initial foundation.

```text
questions/    open research questions
hypotheses/   proposed mechanisms and predictions
experiments/  frozen protocols
runs/         execution manifests and raw artifacts
evidence/     validated, scoped observations and certificates
decisions/    Coordinator state transitions and synthesis
tasks/        bounded handoffs and archival receipts
```

Do not place temporary logs or exploratory scratch files in these directories.
Do not overwrite a record. Create a superseding record that points to the
predecessor.
