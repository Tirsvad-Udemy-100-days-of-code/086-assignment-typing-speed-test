# Risk Analysis (RA)

One per project: `docs/risk-analysis.md`. Records the assumptions the project
rests on, ranks them by what is fatal if false, and the test of the riskiest
one; it also holds risk detail that does not fit the Business Case's Risks table.

Cite in `CrossReference` only if the instance exists (`new-artifact.sh` checks this for you):

- **BC** — the Assumptions, Risks and Recommendation it tests; the decision is
  written back there (`[BC-001]`)

## Required sections (after Metadata / Version History)

1. **Purpose** — what is analysed, and which Business Case assumptions and risks
   it tests.
2. **Assumptions** — one row per assumption: `Rank | Assumption | Fatal if false?
   | Evidence so far | Tested by`.
3. **Test of the Riskiest Assumption** — the assumption, the smallest test that
   could show it false, what is observed and who the people are, the decision
   rule, the result, the decision and who made it.
4. **Risks** — `Risk | Likelihood | Impact | Mitigation | Owner`; only detail
   beyond the Business Case's Risks table.
5. **Open Issues**.

Rules:

- Rank by what is fatal if false, never by what is easy to test.
- Evidence is behaviour (people paid, signed up, used it), not opinion ("would
  you use this?"). Weakest to strongest: an opinion, a sign-up, a deposit or
  payment, sustained use.
- The decision rule (continue, change, stop) is written before the test and is
  not changed after the result. If the rule turns out to be wrong, say so under
  Open Issues and run a new test.
- The user runs the test with real people. The agent drafts the script and
  scores the notes (the `awaiting-evidence` pause in the `create-project`
  skill).
- After the decision, update the Business Case (Assumptions, Risks,
  Recommendation) instead of restating them here.
- `Owner` and the person who decides are stakeholder IDs from the project's
  Stakeholder Analysis, never free text.

## Validating

`RA` has no QC checklist yet (the catalog says so) — check it against these
rules and against the Business Case it tests.
