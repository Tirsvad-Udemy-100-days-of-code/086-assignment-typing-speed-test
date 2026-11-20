# @TITLE@

## Metadata
| Key | Value |
| --- | --- |
| ID | @ID@ |
| CrossReference | @CROSSREF@ |

## Version History
| Date | Status | Author | Reviewer | Change | Commit |
| --- | --- | --- | --- | --- | --- |
| @DATE@ | Proposed | @AUTHOR@ | <reviewer S-ID> | Initial version | pending |

---

## Purpose

<what decision this plan supports, and the milestone whose Go/No-Go depends on it>

## Scope

**In scope**

| Unit of behaviour | Traces to |
| --- | --- |
| <behaviour> | <UC-nnn, operation, quality requirement, or "plain technical task"> |

**Out of scope**

- <what is not tested, and why>

## Levels, tools and environment

| Level | Tool | Folder under `tests/` | Environment | Test data |
| --- | --- | --- | --- | --- |
| Unit | <framework> | `tests/unit/` | local, fakes, no network, no sleep | |
| Integration | <framework> | `tests/integration/` | real database, queue or file system | |
| End-to-end | <tool> | `tests/e2e/` | Docker container or Windows Sandbox | |

## Coverage matrix

One row per unit of behaviour. Each cell lists test case IDs, or `N/A` and the
reason.

| Unit of behaviour | Positive | Negative | Boundary | Edge case | Equivalence | State transition | Concurrency | Race | Async | Timeout and retry | Error handling | Integration | Regression | Exploratory |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <behaviour> | TC-001 | TC-002 | TC-003 | | | N/A: no state | N/A: no shared state | | | | | | | |

## Test cases

| ID | Proves | Setup / input | Expected result | Level | Traces to |
| --- | --- | --- | --- | --- | --- |
| TC-001 | | | | Unit | |

## Boundary values

| Input | Lower limit | Upper limit | Cases (at, below, above) |
| --- | --- | --- | --- |

## Non-functional tests

| Quality | Test | Threshold (a number) | Method |
| --- | --- | --- | --- |

## Risks addressed

| Risk (RA ID) | Test cases |
| --- | --- |

## Exploratory testing

| Charter | Time box | Session note location |
| --- | --- | --- |

## Entry and exit criteria

**Entry**

- <checkable condition before testing starts>

**Exit**

- <checkable condition, for example: every case passes; no open defect of severity high; coverage target met>

## Defect handling

<where defects are recorded, how severity is set, regression test for each fix>

---

@LINKS@
