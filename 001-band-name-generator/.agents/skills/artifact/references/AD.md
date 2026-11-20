# Architecture Description (AD)

One description per system: `docs/architecture-description.md`. It follows
ISO/IEC/IEEE 42010 and indexes the architecture in one place. It is created
only when the project asks for it (see `process/architecture-description.md`);
the default chain does not need it. It does not copy the views or the decision
records, it links to them.

Cite in `CrossReference` only if the instance exists (`new-artifact.sh` checks this for you):

- **BC** — The goals and quality targets the architecture serves
- **SA** — The stakeholders and the concern register (`CN-NNN`)
- **DM, DCD, ERD, SD, BPMN** — The views indexed
- **ADR** — The decisions indexed
- **TM** — The concern coverage and the open inconsistencies
- **TP** — The checks of the quality targets

## Required sections (after Metadata / Version History)

1. **Purpose and Scope** — the system, its boundary and the stakeholders of
   the description.
2. **Views and Viewpoints** — `View | Type | Viewpoint (stakeholders and
   concerns) | Instance`. One row per architectural view.
3. **Concerns** — `Concern (CN-ID) | Stakeholder | Answered by (views) | Gap`.
   A concern no view answers is marked `Gap`, with an owner.
4. **Correspondences** — `Element in view A | Element in view B | Rule`, by the
   terms of the Domain Dictionary (for example a Domain Model concept, its
   class and its entity).
5. **Open Inconsistencies** — the list kept in the Traceability Matrix; copy
   or link it, do not keep a second list.
6. **Decisions** — `ADR | Decision | Concerns it serves`. The rationale stays
   in the ADR.
7. **Quality Characteristics** — the ISO/IEC 25010:2023 characteristics that
   matter, each with a measurable target, the decision that serves it and the
   test or check. Name the ones left out and say so.

The description is in professional IT English and uses the IT terms of the
dictionary. Update it in the same change as a view or a decision it indexes.
