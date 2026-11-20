# Review Record: Python source of gateway 5

## Metadata
| Key | Value |
| --- | --- |
| ID | RC-031 |
| CrossReference | [MIL-005], [QC-PY-001] |

## Version History
| Date | Status | Author | Reviewer | Change | Commit |
| --- | --- | --- | --- | --- | --- |
| 2026-11-20 | Accepted | Jens Tirsvad Nielsen | Stand-in for S01 | Review record; mode autonomous, not independent | [fcb6c43] |

---

## Artifact Under Review

- Instance reviewed: [MIL-005]
- Checklist used: [QC-PY-001]
- Scope: full review of the code of MIL-005 in `src/typing_speed_test/` and `tests/`
- Language and domain: n/a
- Language reviewer: none
- Mode: autonomous, not independent (the reviewer is a stand-in for S01)

## Checklist Results

| # | Criterion | Status | Evidence/Notes |
| --- | --- | --- | --- |
| 1 | Packages, modules, functions, variables, classes and constants follow PEP 8 casing (`snake_case`, `PascalCase`, `UPPER_SNAKE`) | Pass | PEP 8 casing; new constants in UPPER_SNAKE in `constants.py` |
| 2 | Names state purpose in the domain's language; no unexplained abbreviations, no single-letter names outside tiny scopes | Pass | Names follow the dictionary: `calculate_wpm`, `calculate_accuracy`, `TypingResult`, `correct_characters`, `elapsed_seconds` |
| 3 | Code is produced by the project's formatter and passes its linter with no unexplained suppressions | Pass | `ruff check` and `ruff format --check` pass; no new suppression |
| 4 | Every function and method signature is type-annotated, including `-> None` | Pass | All signatures annotated |
| 5 | No bare `except:`, no swallowed exceptions; specific exceptions are raised and the cause is kept (`raise ... from`) | Pass | `InvalidScoreInputError` and `TestNotFinishedError` are raised for bad input; no bare except |
| 6 | No mutable default arguments and no shadowed builtins | Pass | No mutable default; no shadowed builtin |
| 7 | Files, locks and connections are managed with context managers | N-A | No file or connection is opened in this gateway |
| 8 | Public modules, classes and functions have docstrings that say what, not how | Pass | Every new module, class and function has a Doxygen `@brief` |
| 9 | Logging uses `logging`, not `print`; no secrets or personal data in log output | Pass | No print and no logging |
| 10 | Classes and operations trace to the Design Class Diagram they implement; deviations are recorded | Pass | Classes and operations trace to docs/dcd.md. Deviations recorded: (1) `TypingViewModel` has `restart()`, `has_result()` and `result_text()`, not drawn in the DCD; `restart()` only calls `start_test(None)`. (2) No use case builds the result: the view model calls `TypingTest.result()` and then `TypingResult`, which is the flow of the SD `calculate_wpm` and `calculate_accuracy`. (3) The view model raises `NoActiveTestError` before a test starts and `TestNotFinishedError` while it runs. (4) `result()` uses `elapsed_seconds(finished_at)`. (5) The domain imports `constants.py`, as `StartTest` already does, and the import contract holds. (6) Widget names are constants so the GUI test can find them. (7) The view cancels and reschedules its `after` job so a restart never doubles the timer. The DCD rows for the three view model operations are to be added when the design is next revised |
| 11 | Tests exist for new behaviour, are named for the behaviour, and do not depend on order or the network | Pass | 113 tests named for behaviour, parametrised known values for scoring, fake clock, no sleep; three GUI tests in Docker |
| 12 | Type checker runs in strict mode without errors; `Any` is justified in a comment | Pass | `mypy --strict` passes without `Any` |
| 13 | Dependencies are declared and pinned in the project's dependency file, none unused | Pass | `dependencies = []` |
| 14 | Each piece of knowledge (a business rule, constant, format, validation or query) is defined in one place; code is merged only where it expresses the same knowledge, not where it merely looks alike | Pass | The formulas live once in `scoring.py`; `TypingResult` calls them |
| 15 | Imports point inward: business-rule modules import no framework, database, UI or delivery-mechanism code, and there are no import cycles | Pass | Imports point inward; 2 contracts kept |
| 16 | SOLID holds: a class or module has one reason to change; new behaviour is added by extension, not by editing a type test in several places; subclasses honour the contract of their base; protocols are narrow; high-level code depends on protocols or abstract types and receives its implementations | Pass | One reason to change per class; the view only draws |
| 17 | Source is laid out in the layers and folders of the clean architecture folder structure (`domain`, `application`, `infrastructure`, `presentation` packages under `src/`, and `unit`, `integration` and `e2e` under `tests/`), in `snake_case`, and imports between the layers point inward | Pass | Layers unchanged in shape |
| 18 | File and folder names are English, contain no space and no character outside letters, digits, `-`, `_` and `.`, and follow the casing of the language for files | Pass | Names are English, lower case, `_` and `.` only |

## Overall Verdict

Go — every Mandatory criterion passes; no action items

## Action Items

| Action | Owner | Due |
| --- | --- | --- |
| None | S01 | 2026-11-20 |

---

[MIL-005]: ../../milestones/mil-005-step-3-result.md
[QC-PY-001]: ../../../framework/qc/code/qc-programming-python.md
[fcb6c43]: https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/086-assignment-typing-speed-test/commit/fcb6c4319f7e07a55925d8d1fb884b81d08d1965
