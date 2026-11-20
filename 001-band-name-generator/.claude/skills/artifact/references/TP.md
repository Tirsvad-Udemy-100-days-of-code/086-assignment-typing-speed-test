# Test Plan (TP)

Cite in `CrossReference` only if the instance exists (`new-artifact.sh` checks this for you):

- **UC** — The use cases whose flows the test cases cover
- **OC** — The operation contracts whose postconditions and exceptions the test cases cover
- **MIL** — The milestone whose Go/No-Go depends on the plan
- **RA** — The risks that testing mitigates
- **ADR** — Decisions that fix a tool, an environment or a quality target
- **DCD** — The classes and operations the unit tests exercise

## Required sections (after Metadata / Version History)

1. **Purpose** — the decision the plan supports and the milestone it feeds.
2. **Scope** — units of behaviour in scope, each traced to a use case, an
   operation contract, a quality requirement or a plain technical task; and
   what is out of scope, with the reason.
3. **Levels, tools and environment** — unit, integration and end-to-end, the
   tool, the folder under `tests/`, the environment and the test data. An
   end-to-end or GUI test names a Docker container or Windows Sandbox
   (`process/gui-testing.md`).
4. **Coverage matrix** — one row per unit of behaviour, one column per test
   kind of rule 17 of the `coding-conventions` skill. Each cell lists test case
   IDs, or `N/A` and a checkable reason. No cell is empty.
5. **Test cases** — ID (`TC-NNN`), what it proves, setup or input, expected
   result, level, trace.
6. **Boundary values** — the limits of each input and the at / below / above
   cases.
7. **Non-functional tests** — only where a quality requirement exists; each
   with a threshold that is a number.
8. **Risks addressed** — Risk Analysis entries and the cases that address them.
9. **Exploratory testing** — a charter, a time box and where the session note
   is kept.
10. **Entry and exit criteria** — checkable; the exit criteria are what the
    milestone's Go/No-Go cites.
11. **Defect handling** — where defects go, severity, and a regression test for
    every fix.

Rules: one plan per project (`docs/test-plan.md`), grown as milestones add
behaviour; write it before the tests, and nothing goes under `tests/` until it
exists and its milestone is `Accepted` (`process/plan-first-gate.md`). Test
case IDs are stable (`TC-001`, …) so a test in code can cite one. Describe the
expected result as an observable outcome, never "works correctly". The plan is
written in IT Professional English; unit-of-behaviour names use the IT terms of
the dictionary (`DICT`).
