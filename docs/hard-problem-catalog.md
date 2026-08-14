# Hard-problem catalog

The catalog in [`families/catalog.json`](../families/catalog.json) is the
initial atlas of mathematical and computational problem families that Aletheia
can eventually host.

It is deliberately **representative, not exhaustive**. “All hard math
problems” is not a finite or stable set: difficulty depends on the model,
input distribution, parameterization, proof system, approximation target, and
whether the question is algorithmic, undecidable, or conjectural.

The entries therefore record:

- a stable family identifier;
- the research category and problem kind;
- appropriate research lanes;
- the source of difficulty at a high level; and
- the first artifact that should exist before an expensive research effort.

The catalog does not record a blanket `solved` or `unsolved` claim. It also
does not imply that Aletheia has an implementation, proof, algorithm, or
result for any entry. An actual research program must register a narrower
question with an explicit scope and evidence boundary.

## How to extend it

Add a family only when its entry can state:

1. what object or problem is being studied;
2. what makes the selected regime difficult;
3. which lane can reduce uncertainty;
4. what independent checker or certificate is available; and
5. what the first bounded artifact should be.

The next implementation targets should be families with cheap exact or
certificate checks, such as graph coloring, SAT, subset sum, scheduling, and
small Diophantine searches. The point is to validate Aletheia's research
discipline, not to claim progress on the headline problems themselves.
