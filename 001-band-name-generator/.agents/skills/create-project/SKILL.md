---
name: create-project
description: Start or resume a project from an idea. Asks the intake questions, then walks the artifact chain (Business Case, Stakeholder Analysis, Project Plan, milestones, tasks, design) one reviewed step at a time, reading where the project stands from its own documents. Use when the user says "build X", starts a new project, or asks where a project stands or what to do next. Hands phase planning and the sync to the git host to project-planning.
---

# Create Project

The front door for a project that is new or half finished. It asks the
questions, puts the steps in order, and stops at each review. It carries no
method of its own for the steps; it points at the skill or process that does:

| Need | Where it is defined |
| --- | --- |
| Create, edit or review a document | the `artifact` skill |
| Phases, tasks, the sync to Gitea/GitHub, branches, closing issues, pull requests | the `project-planning` skill |
| When code may be written | `framework/process/plan-first-gate.md` |
| How a step is reviewed | `framework/process/review-checklist-process.md` |
| Writing or reviewing code | the `coding-conventions` skill |
| Recording the prompts of a session | `framework/process/ai-prompt-log.md` |

This skill restates none of those. If a rule is needed here, link it.

Paths: `framework/` is the framework mount. A bare `registry/...` or `process/...`
means `framework/registry/...` or `framework/process/...`; `references/...` is
relative to this skill. If `framework/qc/` is empty, run
`git submodule update --init --recursive` before any review.

## Resume

Read the project's own state before anything else. There is no tracker file;
the project already records its state:

1. `docs/artifact-registry.md`: which artifact types have a file, and the
   Product Owner's (PO's) language, domain and register in `Languages`. A row
   whose file does not exist counts as missing. Placeholders such as
   `<language code>` are not state.
2. The files it names: the status of the latest row of each `## Version History`
   (`Proposed`, `Accepted`, `Deprecated`, `Rejected`).
3. `docs/sqa/reviews/`: the verdict of the latest `RC-*` for each reviewed
   instance. No such folder means no review has happened yet: report it as
   waiting for review, not as an error.
4. `docs/milestones/`: the phases, their statuses and their `## Tasks`.

Summarise the state in five lines:

1. Done (see "Workflow order" in `plan-first-gate.md` for what done means).
2. Waiting for review: the document, its status, and its reviewer or "none named".
   A `Proposed` ADR attached to an accepted document is listed here too, and
   "review the ADR" is one of the options.
3. Missing.
4. Blockers: placeholders, missing files, an empty `framework/qc/` (no review
   can start until it is initialised).
5. The next step the order allows. If the Business Case calls the idea a hunch
   and no `RA` exists, the optional riskiest-assumption step is offered before
   the Business Case is reviewed.

Then offer two to four options with your recommendation, as the Phase protocol
does, ask which step to enter, and wait. A missing answer (below) is asked in
the same message. Resume is done when the user names a step; a plain status
question gets the summary and the options and nothing more.

A project that has state is resumed, never restarted. With no artifact files,
run Intake and do not ask which step, even if the registry has rows or
placeholders. If Intake was run but an answer is missing from the documents
(the reviewer, above all), ask only that.

## Intake

Only on the first run. Ask these, with concrete options and your recommendation
where there is a sensible default:

1. What is the idea in one sentence, and which belief would kill it if false?
2. Is the idea already validated by behaviour (people paying, using, asking), or
   is it a hunch? A hunch on something costly is a reason to test the belief
   before the Business Case is reviewed (step 2 of `references/journey.md`). If
   paying customers already exist, the project exists; resume it instead.
3. What is the stage: a prototype, a funded build, a team forming? The stage
   sets how detailed each document is. It does not remove a step of the
   baseline.
4. What are the constraints: duration, budget, a deadline, a team size?
5. Who is the Product Owner, who reviews each step, and who accepts it? A
   reviewer is never the author of what is reviewed.
6. Can the user reach the people the idea is for? Only the user talks to them.
7. What are the PO's language and domain? Take them as `project-planning`
   ("Domain language first") says, and record them in the registry.
8. Does the project have a user interface or an API, and does the Product Owner
   have wireframes or a sketch of the screens (one in the first prompt
   counts)? Ask for them before the presentation layer is built, and name the
   presentation pattern, with the default as the recommendation: MVVM for a
   user interface, MVC for an API (`clean-architecture`, "Presentation layer").

Write the answers into the first documents: the Business Case holds the idea,
the belief (Problem Statement, Assumptions), the stage and the constraints
(Constraints); the registry's `Languages` table holds the language and domain
(edit it by hand); the Stakeholder Analysis holds the people. Until it exists,
note the Product Owner, the reviewer and whether the people can be reached in
the Business Case's Assumptions. Intake is not a document of its own. Done when
the answers are in those documents. A wireframe from the answers is kept with
the use case it illustrates, as `clean-architecture` says.

## Phase protocol

Use these steps for every step of the journey:

1. **Announce.** What the step produces, which decision it forces, the artifact
   type and its QC checklist (both in `registry/artifact-catalog.md`), and your
   rough estimate of the effort (the catalog has none). If the registry has no row
   for the type (for example `ADR`), add one first, with the next version in the
   type's own digits (`0001` for `ADR`, `001` otherwise); `new-artifact.sh`
   refuses without it. Offer to proceed, defer or skip. Say which of the baseline
   steps (`BC`, `SA`, `PP`, `MIL`) are involved: they may be deferred, never
   skipped. Record the reason for a deferral or a skip in an ADR. An ADR needs
   the Business Case file to exist (the `Requires` column of the catalog); it
   may be written against a `Proposed` one. The deferral of the Business Case
   itself is noted in the first document written. An ADR for a skip is reviewed
   with the document it concerns, by the same reviewer.
2. **Decide with the user.** Ask every question the step forces, with concrete
   options and your recommendation. Record a design decision as an ADR and any
   other decision in the document it belongs to. A decision made silently is a
   defect.
3. **Write.** Create or edit the document with the `artifact` skill. Show what
   was written and stop for the user's review.
4. **Review.** The step is done only as `plan-first-gate.md` defines it. Do not
   start the next step on a document that is still `Proposed`; ask for the
   review. Ask who reviews if the intake did not settle it. One exception: the
   Stakeholder Analysis may be drafted on a `Proposed` Business Case, because
   the Business Case needs its stakeholder IDs (step 3 of `references/journey.md`).
   Review needs the checklist file; if it is missing, say so and stop.
5. **Pause for evidence.** When a step needs conversations with people, draft
   the questions or the script and keep them with the document they serve, then
   stop. The user talks to the people; the agent scores the notes the user
   brings back.

When the baseline is `Accepted`, hand over to `project-planning` for the phases,
tasks and issues. Code is a later step and is governed by `plan-first-gate.md`;
this skill does not write code.

## Journey

The order follows the `Requires` column of `registry/artifact-catalog.md`; each
step needs the one before it. For each step, `references/journey.md` gives the
question it answers, the decision it forces, the artifact and checklist, and
when it is done.

| Step | Output | Method |
| --- | --- | --- |
| Intake | answers written into the first documents | this skill |
| Business Case (`BC`), and the analysis documents it needs (`KPI`, `BMC`, `BPMN`) | `docs/business-case.md` and the others | `artifact` |
| Riskiest assumption (`RA`), optional | `docs/risk-analysis.md` | `references/journey.md` |
| Stakeholder Analysis (`SA`) | `docs/stakeholder-analysis.md` | `artifact` |
| Project Plan (`PP`) | `docs/project-plan.md` | `artifact`, `project-planning` |
| Candidate stories, use cases, priority and, for more than one primary actor, a role matrix | `docs/user-stories.md`, `docs/use-case-diagram.md` | `references/journey.md` (step 4a) |
| Milestones (`MIL`) and their tasks | `docs/milestones/` | `project-planning` |
| Use cases and the design artifacts of each | `docs/use-cases/uc-NNN/` | `project-planning` |
| Code | `src/`, `tests/` | `plan-first-gate.md`, `coding-conventions` |

## Common mistakes

| Mistake | Fix |
| --- | --- |
| Starting from the tasks or the code | Resume or Intake first; the baseline comes before both. |
| Restarting a project that has documents | Read the registry and the review records; resume. |
| Treating a `Proposed` document as done | Ask for the review; the step is done as `plan-first-gate.md` says. |
| Adding a tracker file | The registry, the statuses and the review records are the state. |
| Deciding without asking | Ask, and record the answer. |
| Changing an accepted document because the user said something different | If the user's duration, date or scope differs from an accepted Business Case, ask whether to amend it (a new Version History row and a review) or to note the difference in the Project Plan's Open Issues. |
| Letting the author review the work | Ask who reviews at intake; the reviewer is never the author. |
| Contacting stakeholders or customers | Draft the script and stop; only the user talks to people. |
| Copying a rule from `project-planning` or `plan-first-gate.md` into the project | Link it, so there is one definition. |

## Exit checklist

The project is created when:

- [ ] the registry states the PO's language, domain and register;
- [ ] the Business Case, Stakeholder Analysis and at least one milestone are
      `Accepted` with a `Go` review, and the Project Plan is `Accepted` by the
      Product Owner (it has no checklist yet);
- [ ] the first milestone's tasks are rows in its `## Tasks` section and have
      been synced by `project-planning`;
- [ ] every deferred or skipped step has its reason recorded in an ADR;
- [ ] the next piece of work is a task in a milestone, not an item in a chat.

## Forward routing

- For further phases, tasks, the sync, branches and pull requests, continue with
  `project-planning`.
- For code, check `plan-first-gate.md` and continue with `coding-conventions`.
