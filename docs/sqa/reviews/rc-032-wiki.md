# Review Record: Wiki of the Typing Speed Test (QC-WIKI-001)

## Metadata
| Key | Value |
| --- | --- |
| ID | RC-032 |
| CrossReference | [MIL-006], [QC-WIKI-001] |

## Version History
| Date | Status | Author | Reviewer | Change | Commit |
| --- | --- | --- | --- | --- | --- |
| 2026-11-20 | Accepted | Jens Tirsvad Nielsen | Stand-in for S01 | Review record; mode autonomous, not independent | [b16d708] |
| 2026-11-20 | Accepted | Jens Tirsvad Nielsen | S01 | Closed criterion 14 and the language check on S01's confirmation; verdict Go | [413f7a1] |

---

## Artifact Under Review

- Instance reviewed: [MIL-006]
- Checklist used: [QC-WIKI-001]
- Scope: full review of `docs/wiki/` in English, Danish and Bahasa Malaysia
- Language and domain: en, da, ms
- Language reviewer: S01 (accepted the Danish and Bahasa Malaysia wording in chat on 2026-11-20; the first review had none)
- Mode: autonomous, not independent (the reviewer is a stand-in for S01)

## Checklist Results

| # | Criterion | Status | Evidence/Notes |
| --- | --- | --- | --- |
| 1 | The wiki has a `_Sidebar.md`, because the host lists subpages only through it | Pass | `docs/wiki/_Sidebar.md` exists |
| 2 | The sidebar starts with the wiki's title in bold, then one list of the pages in the primary language (English), `Home` first | Pass | Starts with the bold title, then one page list in English with `Home` first |
| 3 | The page list holds a link to every English page of the wiki, and no link points to a page that does not exist | Pass | The list links Home, Setup, steps 1 to 4 and Reflection; every target file exists (checked with a script over all links) |
| 4 | A `**Related**` section follows the page list only when the wiki has related wikis (for example the checklists wiki for a framework wiki); each entry is a link to that wiki's Home. A wiki with nothing related has no such section | N-A | The wiki has no related wiki |
| 5 | A `**Languages**` section is the last section of the sidebar. It has one line per language, the language written in that language, linking to that language's `Home` page | Pass | `**Languages**` is the last section with one line per language linking to its Home page |
| 6 | The sidebar does not repeat the page list per language | Pass | The page list appears once |
| 7 | A sidebar produced by a generator carries a comment that says so and names the generator; the generator is changed, not the page | N-A | The sidebar is written by hand, not generated |
| 8 | The wiki has a `Languages` line on each page (criterion 11), so the sidebar is not the only way to switch language | Pass | Every page starts with the language line, so the language can be switched on each page |
| 9 | Every wiki exists in English and, as a minimum, in the language the project's registry names as the PO language; further languages are added on top, never instead of English | Pass | English and Danish and Bahasa Malaysia exist; the Business Case names English as the PO language |
| 10 | Every English page has a page in each other language of the wiki: the page sets are identical | Pass | Seven English pages, seven Danish and seven Bahasa Malaysia pages: the sets are identical |
| 11 | Every page starts with the language line, with the current language in bold and a link to the same page in each other language | Pass | Each page starts with `**English** · [Dansk](..) · [Bahasa Malaysia](..)` with the current language in bold |
| 12 | A page in a language other than English is named `<Page>-<code>.md`, with a BCP 47 code; English has no suffix | Pass | Danish pages end in `-da`, Bahasa Malaysia pages in `-ms`; English has no suffix |
| 13 | Code blocks, commands, file names and IDs stay in English in every language | Pass | Commands, file names, function names and IDs are English in every language |
| 14 | The sidebar, every page and every link were checked on the published wiki after the change, not only in the repository | Pass | S01 checked the published wiki and its links after the merge and confirmed it in chat on 2026-11-20 |
| 15 | A change to the layout rules (sections, order, naming) is made in the generator or template and in this checklist's source rules together | N-A | No layout rule was changed |
| 16 | The wiki folder (`docs/wiki/`) is flat: every page, `Home.md` and `_Sidebar.md` included, is directly in it, and languages are told apart by file name, never by a subfolder | Pass | `docs/wiki/` is flat: 21 pages and `_Sidebar.md`, no subfolder |

## Overall Verdict

Go: criterion 14 passed on S01's check of the published wiki, and S01 accepted the Danish and Bahasa Malaysia wording; both conditions are closed

## Action Items

| Action | Owner | Due |
| --- | --- | --- |
| Check the published wiki, the sidebar and every link after the merge (criterion 14): done, 2026-11-20 | S01 | 2026-11-21 |
| Read the Danish and Bahasa Malaysia pages and confirm the wording: done, accepted 2026-11-20 | S01 | 2026-11-27 |

---

[MIL-006]: ../../milestones/mil-006-step-4-trainer.md
[QC-WIKI-001]: ../../../framework/qc/artifacts/qc-wiki.md
[b16d708]: https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/086-assignment-typing-speed-test/commit/b16d708dc8181794e36d570d7ad057b0b63e8461
[413f7a1]: https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/086-assignment-typing-speed-test/commit/413f7a180f06a58abeefa481ab8626a2c9ffa854
