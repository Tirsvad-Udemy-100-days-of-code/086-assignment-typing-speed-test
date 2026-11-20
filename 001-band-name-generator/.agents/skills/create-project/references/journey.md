# Journey

The detail behind the "Journey" table in `SKILL.md`: for each step, the question
it answers, the decision it forces, the artifact and the checklist it is
reviewed against, and when it is done.

Artifact types, their checklists and what each requires are copied from
`registry/artifact-catalog.md`; if they differ, the catalog is right. When a
step is done is defined in "Workflow order" of `process/plan-first-gate.md`;
each block below says which of its cases applies.

## How to read a block

- **Question**: what the step settles.
- **Decide**: what to ask the user. Give concrete options and a recommendation,
  and record a design decision as an ADR (any other decision goes in the
  document itself).
- **Artifact**: the short name and default file from the catalog.
- **Reviewed against**: the checklist the step is reviewed against.
- **Done when**: a review record (`RC-*`) with the verdict `Go` and an
  `Accepted` Version History row, or the other condition named in the block.
- **May be**: deferred, or skipped with a reason. The baseline (Business Case,
  Stakeholder Analysis, Project Plan, milestones) is deferred only, never
  skipped. A reason is recorded as `SKILL.md` ("Phase protocol") says.

## Awaiting evidence

Some steps need conversations with people: interviews, a test of an assumption,
a walk-through with a stakeholder. The step then pauses as `awaiting-evidence`.
Only the user talks to the people. The agent drafts
the questions or the script, says what answer would change the decision, and
stops. To let a later session find the draft, keep it in the working tree next
to the document it serves, and name it in the Change text of that document's
latest Version History row ("Awaiting evidence: <file>"); the document stays
`Proposed`. When the user brings the notes back, the agent scores them against
the answers it said would matter and the step continues.

## 0. Intake

- **Question**: what is the idea, and what would make it fail?
- **Decide**: whether the idea is validated by behaviour or a hunch (options:
  validated, hunch; recommend hunch unless people already pay for or use
  something), and the stage (prototype, funded build, team forming; recommend
  the smallest that fits). A hunch about something costly is a reason to run
  step 2. The stage sets how detailed the documents are; it removes no step.
- **Artifact**: none. The answers go into the Business Case, the Stakeholder
  Analysis and the registry (`Languages`).
- **Reviewed against**: nothing; the documents that hold the answers are.
- **Done when**: the answers are written into those documents.
- **May be**: deferred only; the Business Case cannot be written without it.
- **People**: the user answers.

## 1. Business Case

- **Question**: what problem is worth solving, for whom, and should the project
  proceed?
- **Decide**: the scope, in and out (options: the narrowest first release that
  meets the objectives, the full scope; recommend the narrowest); whether the
  cost-benefit is quantified (options: with numbers, qualitative with the
  reason stated); the recommendation, "proceed" or "do not proceed", which is
  the user's to give.
- **Artifact**: `BC`, `docs/business-case.md`.
- **Reviewed against**: `qc-business-case.md`.
- **Done when**: `RC-*` `Go` and an `Accepted` row. If step 2 runs, the review
  waits for its decision.
- **First draft**: the Business Case needs stakeholder IDs that exist only after
  step 3. Write `pending SA` in the Stakeholders table and leave the Reviewer
  cell as the placeholder; draft the Stakeholder Analysis, then fill both and
  add a Version History row. A success criterion that cannot be measured yet
  reads `TBD by the Product Owner`, and is set before the review. These
  placeholders are expected in a first draft, not defects. `S-ID` means the
  `S01`-style IDs of the Stakeholder Analysis. When it exists, remove the intake
  note on the Product Owner and the reviewer from Assumptions.
- **May be**: deferred only.
- **People**: conversations with the people the idea is for are awaiting
  evidence.

Analysis documents the Business Case cites are created when the project needs
them, each reviewed against its own checklist and done on `RC-*` `Go` with an
`Accepted` row; each may be skipped with a reason:

| Type | When it is needed | Reviewed against |
| --- | --- | --- |
| `KPI` | a success criterion needs a measure | `qc-kpi.md` |
| `BMC` | the commercial model is part of the question | `qc-business-model-canvas.md` |
| `BPMN` | a business process is central to the objectives | `qc-bpmn.md` |

## 2. Riskiest assumption (optional)

- **Question**: which belief, if false, ends the project, and is it true?
- **How**, in this order:
  1. List the assumptions that must hold for the idea to work: who has the
     problem, that it hurts enough to act on, that this solution is the one they
     take, that the price or effort is acceptable, that it can be delivered.
     Start from the Business Case draft (Problem Statement, Opportunity,
     Assumptions).
  2. Rank them by what is fatal if false, not by what is easy to test.
  3. For the first one, pick the smallest test that could show it false. Prefer
     the cheapest test that produces behaviour over one that asks for opinions
     (options: a page or message that asks for a sign-up or a deposit, to test
     demand; doing the work by hand for a few people, to test value; a person
     standing in for the automation, to test whether automating it is worth
     it). Evidence runs from weakest to strongest: an opinion, a sign-up, a
     deposit or payment, sustained use.
  4. Write the decision rule before the test: what result means continue,
     what means change (and what to change), what means stop. Do not change it
     after the result.
  5. Pause as `awaiting-evidence`. The user runs the test with real people; the
     agent drafts the script and scores the notes against the rule.
  6. Record the result and the decision, then update the Business Case
     (Assumptions, Risks, Recommendation) instead of restating them.
- **Decide**: which assumption is fatal if false; which test (the options in
  3; recommend the cheapest that produces behaviour); the numbers in the
  decision rule, which are the user's to set.
- **Artifact**: `RA`, `docs/risk-analysis.md`; requires `BC`, so this step starts
  from a Business Case draft. The sections to fill are "Assumptions" and "Test
  of the Riskiest Assumption" (`references/RA.md` of the `artifact` skill).
- **Reviewed against**: no checklist exists for `RA` yet.
- **Done when**: the user has named the decision (continue, change or stop) and
  it is recorded in the Risk Analysis and the Business Case.
- **May be**: offered when the intake says the idea is a hunch; skipped, with the
  reason recorded as `SKILL.md` says, when the idea is already validated by
  behaviour, or on the user's decision for a small prototype that is cheap to
  build. Then update the Business Case Recommendation and Risks so they no
  longer promise the test, and leave the belief listed as untested in
  Assumptions.
- **People**: the test itself is awaiting evidence.

## 3. Stakeholder Analysis

- **Question**: who is affected, who decides, and who reviews?
- **Decide**: who the stakeholders are and how they are classified; who reviews
  and who accepts each category of artifact (options: a named person for each
  role, one person covering several roles; recommend at least one reviewer who
  is not the author of what is reviewed).
- **Artifact**: `SA`, `docs/stakeholder-analysis.md`; requires `BC`. It may be
  drafted while the Business Case is `Proposed` (the one exception to starting
  only on an accepted document), and both are reviewed once the Business Case
  cites the IDs.
- **Reviewed against**: `qc-stakeholder-analysis.md`.
- **Done when**: `RC-*` `Go` and an `Accepted` row.
- **May be**: deferred only.
- **People**: finding out stakeholders' concerns is awaiting evidence.

## 4. Project Plan

- **Question**: when does each phase end, and who owns it?
- **Decide**: the start date and the time limit from the Business Case, or from
  the user if the Business Case has none; the
  phases (options: one gateway per phase, fewer larger gateways; recommend
  gateways that each end in a decision and a deliverable); the owner of each.
- **Artifact**: `PP`, `docs/project-plan.md`; requires `BC` and `SA`.
- **Reviewed against**: no checklist exists for `PP`.
- **Done when**: the row is `Accepted` by the Product Owner, as "Workflow order"
  gives for the Project Plan.
- **May be**: deferred only.

## 4a. Candidate stories, use cases and priority

- **Question**: which things must the system let an actor do, in what order,
  and who may do which?
- **Decide**: the AI proposes, the user accepts, merges or drops:
  1. **Candidate user stories**, from the Business Case goals, the Stakeholder
     Analysis and the intake answers: "As a <actor>, I want <goal>, so that
     <value>", with the actor as an `SA-` ID.
  2. **Use cases**: a story with more than one actor goal is split into use
     cases, one per actor goal at user-goal level, each naming its source
     story; a story that is a technical step stays a plain task.
  3. **Priority**: each story and use case gets a MoSCoW label (Must, Should,
     Could, Won't now) with a reason (Business Case value, risk including the
     riskiest assumption, dependency). The Must rows go into the first
     milestone; the user makes the final call.
  4. **Role matrix**: when the use cases have more than one primary actor, the
     AI suggests roles built from the actors (actors with the same permissions
     share a role) and a matrix of use case by role saying which role may
     perform which use case. It says it is a suggestion for the Product Owner
     to approve, flags use cases shared by several roles and roles that need an
     approver or an administrator, and does not cover which data a role may
     see. With one primary actor it says so and skips the matrix. An
     authorisation model is chosen in an ADR.
- **Artifact**: the candidate stories, priorities and sources in `US`,
  `docs/user-stories.md`; the use case list, priorities and the role matrix in
  `UCD`, `docs/use-case-diagram.md`; requires `BC`, `SA` and `PP`.
- **Reviewed against**: `qc-user-story.md` (criteria 8 and 9) and
  `qc-use-case-diagram.md` (criteria 9 and 10).
- **Done when**: `RC-*` `Go` and an `Accepted` row for both documents; the
  accepted Must and Should rows are the input to step 5.
- **May be**: skipped with a reason for a project with a single, obvious use
  case; deferred otherwise.
- **People**: the Product Owner ranks and approves the roles.

## 5. Milestones and tasks

- **Question**: what must be true at each gateway, and what are the tasks?
- **Decide**: each gateway's deliverable and its Go/No-Go criteria; which tasks
  are goals of an actor and need a use case, and which are plain tasks (the
  rule is in `project-planning`). Publishing the milestones and tasks to the git
  host is the user's decision, as `project-planning` says.
- **Artifact**: `MIL`, `docs/milestones/*.md` with a `## Tasks` section; requires
  `BC`, `SA` and `PP`.
- **Reviewed against**: `qc-milestones-gateways.md`.
- **Done when**: `RC-*` `Go` and an `Accepted` row for the milestone; its tasks
  are rows in it and, once the user has decided to publish them, issues.
- **May be**: deferred only.
- **Method**: `project-planning`.

## 6. Use cases and design artifacts

- **Question**: what does an actor do, and how is it designed?
- **Decide**: which tasks need a use case; which design artifacts each use case
  affects (options: all, only those it changes; recommend only those it
  changes); the Product Owner's term for each concept and its IT term, which
  the dictionary records; which screens have a wireframe (one from intake
  counts) and which are built from their use case and then drawn as a wireframe.
- **Artifact**, each reviewed against its own checklist (listed in the catalog's
  order, not the working order):

  | Type | File | Reviewed against |
  | --- | --- | --- |
  | `UCD`, `US` | `docs/use-case-diagram.md`, `docs/user-stories.md` | `qc-use-case-diagram.md`, `qc-user-story.md` |
  | `UC` | `docs/use-cases/uc-NNN/uc.md` | `qc-use-case.md` |
  | `DM` | `docs/domain-model.md` | `qc-domain-model.md` |
  | `SSD` | `docs/use-cases/uc-NNN/ssd.md` | `qc-ssd.md` |
  | `OC` | `docs/use-cases/uc-NNN/oc.md` | `qc-operation-contract.md` |
  | `SD` | `docs/use-cases/uc-NNN/sd.md` | `qc-sequence-diagram.md` |
  | `DCD` | `docs/dcd.md` | `qc-dcd.md` |
  | `ERD` | `docs/erd.md` | `qc-erd.md` |
  | `TP` | `docs/test-plan.md` | `qc-test-plan.md` |
  | `AD` | `docs/architecture-description.md` | `qc-architecture-description.md` |

  The working order within a use case, and which artifacts a use case needs,
  are in `project-planning` ("Use cases get their own folder"). What each type
  requires before it can be created is the `Requires` column of the catalog.
- **Reviewed against**: the checklist of each type, in the table above.
- **Done when**: each artifact has `RC-*` `Go` and an `Accepted` row.
- **May be**: skipped with a reason for a plain task that no actor performs;
  deferred otherwise.
- **People**: walking a use case through with the people who do it is awaiting
  evidence.

## 7. Code

- **Question**: does the code do what the task says, in the style of the
  project?
- **Decide**: the language and its conventions, unless the project already has
  them (the existing code wins, as `coding-conventions` says); the folder
  structure and the presentation pattern (the defaults of `clean-architecture`:
  MVVM for a user interface, MVC for an API; another pattern is an ADR); which
  planned task the change belongs to. Wireframes are followed as the first
  edition and change only on input from the user or from a use case.
- **Artifact**: source code, `PY`, `CL`, `CPP`, `CS` or `SH` in the catalog.
- **Reviewed against**: the `qc-programming-*` checklist of the language, named
  in the catalog.
- **Done when**: `RC-*` `Go` before the pull request, as "Workflow order" gives
  for code. Writing it at all is subject to `plan-first-gate.md`.
- **May be**: deferred; a project with no code skips it with a reason.
- **Method**: `coding-conventions`.
