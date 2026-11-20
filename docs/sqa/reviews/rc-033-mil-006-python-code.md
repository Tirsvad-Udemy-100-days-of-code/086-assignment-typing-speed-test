# Review Record: Python source of gateway 6

## Metadata
| Key | Value |
| --- | --- |
| ID | RC-033 |
| CrossReference | [MIL-006], [QC-PY-001] |

## Version History
| Date | Status | Author | Reviewer | Change | Commit |
| --- | --- | --- | --- | --- | --- |
| 2026-11-20 | Accepted | Jens Tirsvad Nielsen | Stand-in for S01 | Review record; mode autonomous, not independent | [b16d708] |

---

## Artifact Under Review

- Instance reviewed: [MIL-006]
- Checklist used: [QC-PY-001]
- Scope: full review of the code of MIL-006 in `src/typing_speed_test/` and `tests/`
- Language and domain: n/a
- Language reviewer: none
- Mode: autonomous, not independent (the reviewer is a stand-in for S01)

## Checklist Results

| # | Criterion | Status | Evidence/Notes |
| --- | --- | --- | --- |
| 1 | Packages, modules, functions, variables, classes and constants follow PEP 8 casing (`snake_case`, `PascalCase`, `UPPER_SNAKE`) | Pass | PEP 8 casing; new constants in UPPER_SNAKE in `constants.py` |
| 2 | Names state purpose in the domain's language; no unexplained abbreviations, no single-letter names outside tiny scopes | Pass | Names follow the dictionary: `HighScore`, `HighScoreList`, `save_high_score`, `achieved_on` |
| 3 | Code is produced by the project's formatter and passes its linter with no unexplained suppressions | Pass | `ruff check` and `ruff format --check` pass; one new per-file ignore (`S311` in tests, for seeded `random.Random`) is in `pyproject.toml` with its reason |
| 4 | Every function and method signature is type-annotated, including `-> None` | Pass | All signatures annotated |
| 5 | No bare `except:`, no swallowed exceptions; specific exceptions are raised and the cause is kept (`raise ... from`) | Pass | `JsonHighScoreStore.save` turns `OSError` into `HighScoreStoreError` with the cause kept; `load` catches the specific read and parse errors and returns an empty list on purpose; no bare except |
| 6 | No mutable default arguments and no shadowed builtins | Pass | No mutable default; `HighScoreList.scores` defaults to an immutable tuple |
| 7 | Files, locks and connections are managed with context managers | Pass | The store file is written with a context manager, to a temporary file that then replaces the real one |
| 8 | Public modules, classes and functions have docstrings that say what, not how | Pass | Every new module, class and function has a Doxygen `@brief` |
| 9 | Logging uses `logging`, not `print`; no secrets or personal data in log output | Pass | No print and no logging |
| 10 | Classes and operations trace to the Design Class Diagram they implement; deviations are recorded | Pass | Classes and operations trace to docs/dcd.md. Deviations recorded: (1) `TypingViewModel` receives `ListSampleTexts`, `SaveHighScore` and `ListHighScores` by constructor injection. (2) Extra view model operations `choose_text`, `sample_text_labels`, `current_label`, `can_choose_text`, `high_score_lines`; `save_high_score` returns the cached list when the store fails and the status line says so. (3) `CompositionRoot.build(clock, high_score_path)` and `BuiltInSampleTextSource(rng)` take injected values for tests. (4) `JsonHighScoreStore(path=None)` defaults to the home folder file. (5) `JsonHighScoreStore` imports the application's `HighScoreStoreError`, which the layers allow. (6) The ten-entry limit is enforced by `HighScoreList.add`, also when `load` adds each entry. (7) Widgets are named on their frames. (8) The high score list sits under the Restart button and not in a column beside the result, because a column does not fit in 720 px. The DCD rows for the added view model operations are to be added when the design is next revised |
| 11 | Tests exist for new behaviour, are named for the behaviour, and do not depend on order or the network | Pass | 174 tests named for behaviour: seeded choice, ranking, limit and ties, fake store and clock, JSON round trip, missing, corrupt and wrong-shape files, unwritable folder; four GUI tests in Docker; no test touches the real home folder |
| 12 | Type checker runs in strict mode without errors; `Any` is justified in a comment | Pass | `mypy --strict` passes without `Any` |
| 13 | Dependencies are declared and pinned in the project's dependency file, none unused | Pass | `dependencies = []` |
| 14 | Each piece of knowledge (a business rule, constant, format, validation or query) is defined in one place; code is merged only where it expresses the same knowledge, not where it merely looks alike | Pass | Each rule is defined once; JSON keys are constants |
| 15 | Imports point inward: business-rule modules import no framework, database, UI or delivery-mechanism code, and there are no import cycles | Pass | Imports point inward; 2 contracts kept |
| 16 | SOLID holds: a class or module has one reason to change; new behaviour is added by extension, not by editing a type test in several places; subclasses honour the contract of their base; protocols are narrow; high-level code depends on protocols or abstract types and receives its implementations | Pass | One reason to change per class; the view only draws |
| 17 | Source is laid out in the layers and folders of the clean architecture folder structure (`domain`, `application`, `infrastructure`, `presentation` packages under `src/`, and `unit`, `integration` and `e2e` under `tests/`), in `snake_case`, and imports between the layers point inward | Pass | Layers unchanged in shape; `tests/integration/` added |
| 18 | File and folder names are English, contain no space and no character outside letters, digits, `-`, `_` and `.`, and follow the casing of the language for files | Pass | Names are English, lower case, `_` and `.` only |

## Overall Verdict

Go — every Mandatory criterion passes; no action items

## Action Items

| Action | Owner | Due |
| --- | --- | --- |
| None | S01 | 2026-11-20 |

---

[MIL-006]: ../../milestones/mil-006-step-4-trainer.md
[QC-PY-001]: ../../../framework/qc/code/qc-programming-python.md
[b16d708]: https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/086-assignment-typing-speed-test/commit/b16d708dc8181794e36d570d7ad057b0b63e8461
