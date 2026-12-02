# Decisions: archielabs-brand-ds

The reasoning behind significant product, design and engineering decisions in this system: alternatives turned down, changes of direction, trade-offs, and constraints whose reason isn't obvious.

It's here so people and AI agents can tell an intentional decision from an inconsistency, and don't reopen what was already weighed. It isn't a specification, a changelog or a log of work done. A current rule and the reason needed to keep it live in [PRD.md](PRD.md), [DESIGN.md](DESIGN.md) or a format's SPEC.md; this file holds the history that doesn't fit there.

**How to use it:** grep it for the area before significant work, and don't propose again what an entry says was turned down without saying so. Add or update an entry when a decision like the ones above is made. Newest first.

**Entry format:** a dated title naming the area; **Decision**, **Rationale** ("Unknown." when nobody recorded why) and **Status** always; **Alternatives**, **Scope** and **References** when they add something. Status is one of: Approved (decided explicitly), Inferred (reconstructed from docs, code or history), Proposed (recommended, not decided), Rejected (explicitly turned down), Superseded (replaced; link to the entry that replaces it).

---

## 2026-12-02 — Semantic color roles drafted in archielabs-brand.ds, not refined in archielabs.ds

**Decision:** the tone model of archielabs.ds (`colors/tone/<family>/<role>` plus a separate `colors/foreground`) is rebuilt in `archielabs-brand.ds`'s `semantic` collection, with the Archie Labs palettes: brand denim, accent amethyst, emphasis cerulean, neutral gray, info cerulean, destructive pomegranate. Two refinements found in archielabs.ds are applied here, not there: the status families' `emphasis` role is named `prominent`, and `danger` points to `destructive` and is marked deprecated. success and warning wait for green and amber palettes. `on-emphasis` is dark gray, not white as in archielabs.ds's Archie mode.

**Rationale:** the maintainer chose to build the model in the brand file over editing archielabs.ds, which is shared by the intercept, Archie and Itopia modes and implemented in the archielabs repo's theme.css; the reason for that choice wasn't stated. In archielabs.ds, `danger` duplicates `destructive` in all six modes (its base variable is even named `danger/destructive`) and nothing in the archielabs repo's code or docs uses it, so it's kept only as an alias. The status `emphasis` role sits where the core families' `prominent` sits and clashes with the `emphasis` family's name. White on cerulean is about 2.9:1, below the 4.5:1 text needs. success and warning were left out rather than mapped to colors nobody has chosen.

**Alternatives:** applying the same refinements to archielabs.ds (rename and danger alias, no deletions), or doing the work from the archielabs repo, where its token source lives. Generating green and amber palettes now. Neutral slate instead of gray; accent gray as in archielabs.ds's Archie mode. None were picked.

**Scope:** `archielabs-brand.ds`, `semantic` collection only. archielabs.ds and the archielabs repo are unchanged, and this repository has no token file yet ([PRD.md](PRD.md), "Design requirements": how the foundations' values are stored is still open).

**References:** [DESIGN.md](DESIGN.md), "Semantic color roles point to primitives, with deliberate exceptions"; [PRD.md](PRD.md), "Brand inputs needed".

**Status:** Approved

## 2026-12-02 — Deliverables made as Claude Slides and Claude Docs, no Office templates for now

**Decision:** decks are Claude Slides on claude.ai, styled by the Archie Labs Design System artifact, which is designed in Figma and published from this repository. Documents are Claude Docs, brand-light: Archie Labs structure, voice and content rules, fonts from Docs' list, no brand colors. Both export to Office formats and PDF when needed. The system makes no PowerPoint or Word templates, and no code that fills them, for now.

**Rationale:** the maintainer decided not to take on PowerPoint for now, and wants the brand designed in Figma to feed generation on claude.ai, where the team works. A Design System artifact set as the default styles every Claude Slides deck with no extra step, and the same artifact is the brand guide. Documents follow decks onto claude.ai. Claude Docs can't take a design system (fonts from a fixed list, five text colors, no page size), and brand-light documents were chosen over keeping Word templates for documents or laying documents out as Slides.

**Alternatives:** Office templates filled with python-pptx and python-docx (the earlier direction, below). Postponing presentations. PowerPoint files built from code with no template. For documents: Word templates, or documents laid out with Slides. None were picked.

**Scope:** formats, the MVP's templates and examples, the technology check (now a platform check), and the units of the foundations, which is still open ([PRD.md](PRD.md), "Design requirements").

**References:** [PRD.md](PRD.md), "Formats" and "Distribution and consumption"; [ARCHITECTURE.md](ARCHITECTURE.md).

**Status:** Approved

## 2026-12-02 — Brand guide: a claude.ai artifact, not Storybook

**Decision:** people see the brand (colors, typefaces, logos, assets, approved examples) in a brand guide published as a claude.ai artifact, generated from the repository. It's part of the MVP. It had been listed as a future capability.

**Rationale:** the maintainer wanted a place to show colors, assets and examples, and first thought of keeping Storybook for it. The artifact was recommended and chosen instead: the team works on claude.ai, so the guide sits where they already are; Storybook is built to show UI components, and this system has none; and keeping it would bring back Node, React, npm and hosting, which the repository dropped.

**Alternatives:** keeping Storybook, which would reverse the repository's repurposing (below). A static HTML page generated by a script, opened locally or hosted. Deciding once the brand assets exist. None were picked.

**References:** [PRD.md](PRD.md), "Distribution and consumption" and "MVP scope"; [ARCHITECTURE.md](ARCHITECTURE.md), "Technical recommendations".

**Update:** the brand guide is the Archie Labs Design System artifact, which also styles every deck, decided with the move to Claude Slides (above).

**Status:** Approved

## 2026-12-02 — Generation technology: template first, tool not yet chosen

**Decision:** deliverables are generated by filling native Office templates (`.potx`, `.dotx`) that the maintainer builds in PowerPoint and Word. python-pptx and python-docx are the leading candidates, to be tested before any is adopted.

**Rationale:** the requirements call for native, editable files whose masters, layouts and styles survive generation and editing. A tool that fills an existing template keeps the design in a file the maintainer can edit.

**Alternatives:** PptxGenJS, which builds decks from code but can't open an existing template, so the design would live in code instead. Relying on Claude's built-in PowerPoint and Word skills in claude.ai, still to be evaluated. Editing the template's XML directly (unpack, edit, zip), the way claude.ai's built-in PowerPoint skill fills templates: kept as the fallback for documents if python-docx isn't available in claude.ai's sandbox.

**Evidence so far:** a local run confirmed that both libraries fill `.potx` and `.dotx` templates once the content type is swapped on opening, and keep masters, layouts, sizes and styles. The claude.ai run is still to come ([ARCHITECTURE.md](ARCHITECTURE.md), "Technology check").

**References:** [ARCHITECTURE.md](ARCHITECTURE.md), "Technical recommendations" and "Technology check".

**Status:** Superseded by "Deliverables made as Claude Slides and Claude Docs, no Office templates for now" (above). The evidence stays here for when native Office templates return (PRD.md, "Future capabilities").

## 2026-12-02 — Skills live in `skills/` at the root

**Decision:** the generation skills live in a root `skills/` folder, linked into `.claude/skills/` locally for Claude Code and packaged for other channels. The starting structure had put them in `.claude/skills/`.

**Rationale:** skills are a product the system ships to consumers. In this repository `.claude/` holds each person's local Claude Code setup and is ignored by Git, so skills there wouldn't be versioned or shared. A root folder also keeps them neutral to any one AI provider.

**Alternatives:** `.claude/skills/`, committed by changing the ignore rules. Turned down because personal and project setup would share one folder.

**Status:** Proposed

## 2026-12-02 — Formats: 16:9 presentations, US Letter documents, PDF to share

**Decision:** the requester chooses the format for each deliverable. Presentations are 16:9 widescreen, documents portrait US Letter, and PDF is the main way deliverables are shared.

**Rationale:** 16:9 is the default in both PowerPoint and Google Slides, so one set of layouts works in either tool. A single document size keeps one set of document layouts.

**Alternatives:** 16:9 for documents too (one page size for everything), A4, and Letter plus A4. None were picked.

**References:** [PRD.md](PRD.md), "Formats"; [DESIGN.md](DESIGN.md), "Rules to protect".

**Status:** Approved. The US Letter part is superseded: documents are Claude Docs, which set no page size ("Deliverables made as Claude Slides and Claude Docs", above).

## 2026-12-02 — Repository repurposed as a brand and communications system

**Decision:** this repository started from a React component library template (UCL: React, Tailwind, shadcn/ui, Storybook, an npm package). It's repurposed as an AI-ready brand and communications system for business deliverables. All web application infrastructure was removed, and the specs moved from a `prds/` folder to a root [PRD.md](PRD.md) plus one SPEC.md per format.

**Rationale:** the system produces presentations, documents and PDFs, not screens. Web tooling and its conventions (pixels, breakpoints, components) would mislead people and agents, and nothing from the template was specific to Archie Labs.

**Alternatives:** keeping the component library for web-based deliverables. Turned down: no web or interactive deliverables are in scope. The removed files can be recovered from the initial commit if that changes.

**References:** [PRD.md](PRD.md), [ARCHITECTURE.md](ARCHITECTURE.md), [documents/project-brief.md](documents/project-brief.md).

**Status:** Approved
