<!--
Created: Dec 02, 2026
Created by: Julio Caunedo
Last updated: Dec 02, 2026
Latest update: Recorded why the MVP examples are a pitch deck and a client proposal: the system's first objective is to communicate value, present business opportunities and turn prospects into clients, and those two deliverables do that. Earlier today: set the system's core content types: pitch deck, capabilities deck, project specifications, roadmap and client proposal, all generated on claude.ai under the system's guidance. The MVP's approved examples are a pitch deck and a client proposal; recipes for all five follow right after the MVP. Earlier today: settled ownership: Julio Caunedo maintains the system, and Julio Caunedo and Albert Santalo both approve every change to brand standards and rules and every new deliverable type. Earlier today: settled the channels: consumers, leadership included, use Claude on claude.ai in the Archie team workspace, the maintainer uses Claude Code, and the Office templates serve anyone working by hand. Why: the team works on claude.ai, not in Claude Code. Earlier today: Archie Labs has its own brand identity, separate from Archie's, and the name is always written "Archie Labs". The Archie Labs brand assets don't exist yet: they're pending, to be created, which makes creating them the first step of the brand foundations.
Recent updates: Created the PRD: purpose, users, formats, the generation workflow, functional, design and AI requirements, distribution, quality assurance, governance, the MVP, the roadmap and success criteria.
Scope: the whole Archie Labs Brand & Communications System, as an internal product: what it is, who it serves, what it produces, how people and AI agents use it, how it's checked and governed, and what the MVP includes. Format-level rules go in each format's SPEC.md, which this PRD links to.
Purpose: the foundation for every architecture and implementation decision in this repository. Nothing is built (foundations, templates, generators, skills) before this PRD defines it.
-->

# Archie Labs Brand & Communications System

**Audience:** everyone at Archie Labs who requests or writes deliverables, the AI agents that produce them, and the system's maintainer.
**Description:** an AI-ready source of truth for the Archie Labs brand that turns approved design standards into consistent, editable, branded business deliverables.
**Source:** this repository. How the parts fit together is in [ARCHITECTURE.md](ARCHITECTURE.md).
**Status:** Defined, not built. The brand foundations aren't approved yet ("Brand inputs needed"). No templates, generators or skills exist.

---

## Purpose

Archie Labs is Archie's professional services arm: custom builds and consulting. Clients and prospects judge much of its work through deliverables: presentations, proposals, reports and documents. This system makes the Archie Labs standard the default for every one of them. Anyone at Archie Labs asks for a deliverable in plain words, and a person or an AI agent produces it on brand, well structured and editable, without a designer working on each one.

It's not a web application, a UI component library or a folder of templates. It's a set of approved standards that people and AI agents can read and apply, and the templates, skills and checks that put those standards to work. **The goal isn't only to standardize design. It's to make design standards executable by AI.**

ℹ️ Related: a summary for leadership is in [documents/project-brief.md](documents/project-brief.md). How the repository is organized is in [ARCHITECTURE.md](ARCHITECTURE.md), the design language in [DESIGN.md](DESIGN.md), and the reasons behind significant decisions in [DECISIONS.md](DECISIONS.md).

## Vision

Any request, such as "Create a 10-slide client presentation introducing Archie Labs, our capabilities, delivery methodology and proposed next steps", becomes a finished, editable deliverable that looks and reads like Archie Labs. The requester supplies the content and the intent. The system handles the design.

In practice, the system feeds, defines and guides how Archie Labs deliverables are generated on claude.ai. Its first job is the five deliverables Archie Labs makes for clients: pitch decks, capabilities decks, project specifications, roadmaps and client proposals ("Content types").

The approach mirrors Archie's own: clarity before code. Archie writes a blueprint before it generates an app. This system defines a deliverable's structure and message before anyone designs a slide.

## Business objectives

- **First, win clients:** communicate the value of what Archie Labs offers, present business opportunities, and turn prospects into clients. The MVP starts here ("MVP scope").
- Every Archie Labs deliverable reads as the same company, whoever made it.
- Anyone at Archie Labs can produce a professional deliverable without design skills or a designer's time.
- AI agents produce deliverables that follow the standards, instead of drafts a designer has to fix.
- Brand standards change in one place and reach every template and output.

ℹ️ No metrics or targets are set. See "Success criteria" and Open questions.

## Who it serves

| Role | Who | Does |
| --- | --- | --- |
| Consumer | Consultants, delivery and project leads, business development, leadership | Supplies content, states the objective and audience, requests deliverables, reviews and sends them |
| Maintainer | Julio Caunedo, the designer responsible for the brand | Keeps brand definitions, design standards, templates, skills, validation rules, versions and governance |
| Approvers | Julio Caunedo and Albert Santalo | Both approve every change to brand standards and rules, and every new deliverable type. Albert Santalo also approves contract clauses ("Governance and ownership") |
| AI agent | Claude, and other compatible AI environments where possible | Produces and reviews deliverables within the approved standards |
| Reader | Clients, prospects, partners, Archie leadership | Receives the deliverable. Rarely uses the system, but it's built for them in the end |

✅ **Resolved:** Julio Caunedo maintains the system. Julio Caunedo and Albert Santalo are its approvers, and a change needs both of them to approve it.

Consumers never need to know how the system works inside. Maintenance and consumption are separate: a consumer asks for a deliverable and reviews it; only the maintainer changes the standards.

## What users need

- **Consumers:** to ask in plain words and get a deliverable they can send after a review; never to specify fonts, colors, margins or layouts; to edit the result in their usual tool without breaking its design; to know what's missing or unconfirmed in a draft.
- **The maintainer:** one place to change a standard and have every template, skill and check follow; a way to tell whether a deliverable meets the standards without reviewing each one by eye.
- **AI agents:** standards written as explicit rules with reasons and examples; specifications they can load for the format at hand; machine-readable values they use directly; a check to run on their own work.
- **Readers:** clear, credible, consistent deliverables that read well on screen, as a PDF and printed.

## Supported deliverables

### Formats

The system starts with three formats. Each inherits the shared brand foundations and adds its own format-specific standards and generation requirements.

- **Presentations:** PowerPoint (`.pptx` deliverables, `.potx` template). Specification: `deliverables/presentations/SPEC.md`.
- **Documents:** Word (`.docx` deliverables, `.dotx` template). Specification: `deliverables/documents/SPEC.md`.
- **PDF:** a distribution and publishing format, exported from an approved presentation or document. Specification: `deliverables/pdf/SPEC.md`.

ℹ️ The three SPEC.md files are written in the MVP ("MVP scope"). Until then, the rules below are the authority.

The requester chooses the format for each deliverable.

✅ **Resolved:** presentations use **16:9 widescreen**, the standard size PowerPoint and Google Slides both start with, and the system's default format. No other slide size is supported. Slide layouts are designed once for 16:9, so a deck looks the same in either tool and doesn't reflow when it moves between them.

✅ **Resolved:** documents use **portrait US Letter**, so they print and read like a normal document. A4 isn't supported.

✅ **Resolved:** **PDF is the main way deliverables are shared,** so every deliverable is designed to work as a PDF:

- Nothing that carries meaning relies on animations, transitions or video.
- Content never lives only in speaker notes.
- Fonts are embedded.
- Links and the table of contents still work in the PDF.

ℹ️ Google Slides and Google Docs open the PowerPoint and Word files the system produces. The MVP doesn't produce native Google files, or Claude's own Slides and Docs. Both are listed under "Future capabilities".

⚠️ **Constraint:** Google Slides and Google Docs only render fonts from Google Fonts. A brand typeface that isn't on Google Fonts is replaced when a file is opened there. The typography decision has to account for this ("Brand inputs needed").

PDF gets its own workflow only when a deliverable needs something the presentation and document workflows can't achieve.

### Content types

What a deliverable is about. Each gets a recipe: its purpose, audience, required inputs, sections in order and the layouts it uses.

✅ **Resolved:** the system is built first for five client deliverables, its core content types:

| Content type | What it's for | Read by | Format |
| --- | --- | --- | --- |
| Pitch deck | Win a specific client opportunity: their challenge, our approach, why Archie Labs | The client's decision-makers | Presentation |
| Capabilities deck | Introduce Archie Labs: who we are, what we do, how we deliver, past work | Prospects, partners | Presentation |
| Project specifications | Define what we'll build for a client: scope, users, requirements, modules, technical approach | Client stakeholders and technical teams | Document |
| Roadmap | Lay out a client project's phases, milestones and timeline | Client stakeholders | Presentation or document, as the requester chooses |
| Client proposal | Propose a project: the problem, our approach, scope, timeline, team and price | The client's decision-makers | Document |

⚠️ **Assumption:** a pitch deck is made for one client opportunity, and a capabilities deck is general, for any audience. That's what tells the two apart. Also in Open questions.

The MVP's approved examples are a pitch deck and a client proposal ("MVP scope"). Recipes for all five follow right after the MVP, starting with those two.

Later candidates, each added when the need shows: statements of work, discovery and findings reports, status reports, workshop decks, case studies, executive summaries, one-pagers, investor presentations, white papers, business reports, internal communications, marketing collateral, business stationery, branded spreadsheets.

Adding a format or a content type must not require restructuring the repository: a new format is a new module under `deliverables/`, and a new content type is a new recipe in an existing one.

## How a deliverable gets made

The same workflow for an AI agent and, where it applies, a person working by hand:

1. **Understand the request.** What's being asked for, from what content.
2. **Identify the deliverable.** Its format, content type, purpose and audience. The agent asks when one of these can't be told from the request.
3. **Load the standards.** The brand foundations, the format's specification and, once they exist, the content type's recipe.
4. **Gather inputs.** The agent asks for anything required that's missing: the client, the objective, the facts, the numbers, the dates.
5. **Agree the outline.** The agent proposes the structure and each section's key message, and marks which content comes from the inputs and which it drafted. The requester edits and approves it. A short deliverable the requester has already outlined skips this step.
6. **Select layouts.** The agent picks templates and layout patterns by what each piece of content has to communicate, not one structure for every deck.
7. **Generate.** The agent produces a native, editable file from the approved template.
8. **Render and inspect.** Where rendering is available, the agent looks at every page of the result.
9. **Validate and correct.** The agent runs the checks ("Quality assurance") and fixes what fails. What it can't confirm stays as a visible placeholder.
10. **Deliver.** The agent hands over the file, a PDF when asked, and a list of placeholders and anything it couldn't confirm. The requester reviews it and sends it. The agent never sends anything outside Archie Labs.

## Functional requirements

### Brand foundations

- One shared source of truth for the brand: identity, logo variants and usage, color palette and approved combinations, typography and hierarchy, spacing, composition and alignment, layout grids, graphic elements, iconography, photography and illustration, data visualization, voice and tone.
- Values that tools consume directly (colors, type, spacing, grids) are machine-readable. Rules that need judgment (composition, imagery, voice) are written guidelines with examples and counterexamples.
- A definition that isn't approved yet is marked pending, never filled with a guess.

### Presentations

The presentation specification defines: slide dimensions, margins and grid; typography hierarchy; content density; titles and subtitles; background treatments; logo position; page numbers; headers and footers; image placement; chart, table and diagram styling; alignment and composition; narrative and presentation structure.

It supports these layout patterns: cover, agenda, executive summary, section divider, single column, two columns, image and text, comparison, key metrics, chart or table, process or workflow, timeline or roadmap, case study, quote, closing.

The template uses native PowerPoint themes, slide masters, layouts and placeholders, so a generated deck is editable like any well-built PowerPoint file.

### Documents

The document specification defines: page size and margins; cover page; heading hierarchy; body text; paragraph spacing; lists; tables; callouts; images and captions; headers and footers; page numbers; executive summary; table of contents; references; appendices; confidentiality notice.

The template uses native Word paragraph, character and table styles, sections and fields. A document keeps its design when someone edits its content: new text takes the right style, tables keep their look, the table of contents updates.

### PDF

- A PDF is exported from an approved presentation or document, so it matches its source exactly.
- The PDF rules under "Formats" apply to every PDF.

### AI skills

Team members produce deliverables through natural language requests, with three initial skills:

- **create-presentation:** produces a branded, editable PowerPoint presentation from the requester's content, objective, audience and intent.
- **create-document:** produces a branded, editable Word document with the right structure, styles and template.
- **brand-review:** checks a generated or existing deliverable against the brand standards and the format's specification, and reports what fails and how to fix it.

Every skill reads the shared foundations and specifications. No skill keeps its own copy of a brand rule. A new skill is added only when there's a demonstrated need.

### Distribution

- The Git repository is the authoritative source of truth.
- Consumers reach the system where they already work, through shared skills, packaged assets and native Office templates, without cloning the repository.
- Sharing the repository doesn't make its contents available to every AI environment. Each environment gets the system through a distribution mechanism that's tested in it ("Distribution and consumption").

## Design requirements

- **Format-agnostic tokens.** Design tokens never depend on CSS, Tailwind, browsers or other web concepts.
- **Explicit units.** Measurements are given in units each format understands (points, inches, millimeters), with explicit mappings where a format needs a conversion. Never pixels.
- **No invented standards.** Colors, typefaces, logos and visual standards come only from approved brand material. A missing definition is marked pending.
- **Shared foundations, format-specific adaptations.** A slide and a document page express the same brand differently. Each format's specification adapts the foundations without redefining them.
- **Consistency without rigidity.** Layouts are chosen by what the content has to communicate. The standards set the boundaries. Agents apply professional judgment within them.
- **Same bar for every deliverable.** An internal memo meets the same quality bar as a client proposal.
- **Accessible.** Text contrast, reading order, alt text for meaningful images, and color never used as the only way to convey meaning. The accessibility guideline sets the specifics.

The overall design language is in [DESIGN.md](DESIGN.md).

## AI generation requirements

- **Apply the standards without being asked.** The requester never has to specify typography, colors, margins or layout.
- **Never redefine an approved standard.** An agent that finds a standard that doesn't fit a request says so. It doesn't work around the standard.
- **Ask, don't guess.** When a required input is missing, the agent asks for it or leaves a visible placeholder.
- **Facts come from people.** Agents never invent client names, results, metrics, quotes, prices, dates, team members or commitments.
- **No legal drafting.** Agents never write contract or legal terms. A statement of work uses only approved clause text, word for word ("Governance and ownership").
- **Name things correctly.** Archie, Archie Core and Archie Labs are three different things and are never used interchangeably. The name is always written "Archie Labs": two words, both capitalized. Competitors are described accurately and fairly: the critique is about the approach, never the company.
- **A person sends.** Agents never send, share or publish a deliverable outside Archie Labs.
- **Provider-neutral where possible.** Standards are plain files (Markdown, JSON) that any capable AI environment can read. Skills follow an open skill format where one exists.

✅ **Resolved:** client information may be used with AI agents to make deliverables, for now. It's an interim rule: it holds until the company sets a written policy on client information and AI tools, and this PRD changes to follow that policy. Whatever the policy says, the system itself never stores client content: no client names, data or documents in its rules, templates or examples, which use made-up data.

## Distribution and consumption

| | Maintainer | Consumer |
| --- | --- | --- |
| Works in | This repository, with Claude Code | Claude on claude.ai, and PowerPoint or Word |
| Gets the system through | The repository itself | Shared skills, native Office templates, packaged assets |
| Changes | Standards, templates, skills, checks | Nothing in the system. Only their own deliverables |

✅ **Resolved:** the MVP supports three channels:

- **Claude on claude.ai, in the Archie team workspace,** for consumers, leadership included: the skills are shared with the organization, so anyone can ask for a deliverable in the claude.ai web, desktop or mobile apps. This is the main channel, because the team works on claude.ai, not in Claude Code.
- **Claude Code,** for the maintainer, working in this repository.
- **Native Office templates,** for anyone who builds a deliverable by hand in PowerPoint or Word.

Other AI environments that can load the same skills and standards come later.

⚠️ **Constraint:** claude.ai can't read this repository. Everything a skill needs there (foundations, specifications, templates, checks, and the code that generates and checks files) travels inside the skill's package, and runs in claude.ai's own environment.

Each skill shared outside the repository is packaged with the foundations and specifications it needs, generated from the repository. It's never edited by hand, so the repository stays the only source.

## Quality assurance

Every deliverable is checked for:

- Brand compliance: approved typefaces, colors and logo usage.
- Layout: consistency, alignment, spacing and visual hierarchy.
- Content density: no overcrowded slides or pages.
- Text overflow and clipping.
- Image quality, and chart and table readability.
- Accessibility.
- Native editability: real placeholders, styles and tables, not text boxes and pictures of text.
- File integrity: the file opens without errors or repair prompts in PowerPoint or Word.
- Content completeness: every required section present, every placeholder listed.

Checks a program can make (fonts, colors, page size, required sections, overflow, file integrity) are automated, and never left to AI judgment alone. Checks that need an eye (hierarchy, composition, image quality) combine AI visual review of rendered pages with the requester's review. A generated deliverable is rendered and inspected whenever rendering is available.

## Governance and ownership

- **One source of truth.** Every standard is defined once. Templates, skills, packages and guides are built from it or point to it, and never duplicate it.
- **Specifications before implementation.** A template, generator or skill is built only after its specification exists.
- **Changes are reviewed.** A change to a brand standard goes through a pull request, is recorded in [CHANGELOG.md](CHANGELOG.md), and is approved by both approvers, Julio Caunedo and Albert Santalo. A new deliverable type (a format, template or content-type recipe) needs the same approval before the team uses it. Each individual deliverable is still reviewed and sent by its requester ("How a deliverable gets made"). A decision someone might reopen gets its reason in [DECISIONS.md](DECISIONS.md).
- **Versioned.** The system has a version, and each release is tagged ([CONVENTIONS.md](CONVENTIONS.md), "Versioning"). Packaged skills and templates carry the version they were built from.

✅ **Resolved:** Albert Santalo provides and keeps the approved clauses for statements of work. A new clause, or a change to one, needs Albert's approval before any deliverable uses it. When a statement of work needs a term no approved clause covers, the agent leaves a visible placeholder and says the clause needs Albert's approval.

## Brand inputs needed

✅ **Resolved:** Archie Labs has its own brand identity, separate from Archie's. Its foundations are its own, and nothing is taken from the Archie brand.

⚠️ **Pending:** the Archie Labs brand assets don't exist yet. They're to be created.

Nothing below is defined yet. Each item stays pending until it's created and approved. None will be invented.

- **Logo:** approved files for every variant (full, mark, light and dark backgrounds), clear space and minimum size, and misuse examples.
- **Color:** the palette with exact values, approved combinations, and a chart palette.
- **Typography:** typefaces and their licenses (embedding in Office files and PDFs), and how they behave in Google Slides and Docs ("Formats").
- **Imagery and illustration:** style, sources and licensing.
- **Icons and graphic elements:** the icon set and any brand shapes or patterns.
- **Voice and tone:** how Archie Labs sounds, by audience.
- **Approved text:** the confidentiality notice, standard disclaimers and statement-of-work clauses (Albert Santalo).
- **Reference material:** current Archie Labs deliverables to audit, and content cleared for use in approved examples.

## MVP scope

1. Approved brand foundations.
2. The core repository documentation.
3. The presentation specification.
4. The document specification.
5. One PowerPoint master template.
6. One Word template.
7. One approved presentation example.
8. One approved document example.
9. The create-presentation skill.
10. The create-document skill.
11. The brand-review skill.
12. A basic validation workflow.
13. Onboarding and distribution instructions for the team.

The MVP doesn't implement every content type. It proves the two formats end to end.

✅ **Resolved:** the approved presentation example is a pitch deck, and the approved document example is a client proposal, both with made-up client data. They're the two deliverables that present a business opportunity and turn a prospect into a client, the system's first objective ("Business objectives").

## Roadmap

1. **Specifications and setup.** This PRD, the core documentation, the repository restructured for its purpose.
2. **Brand foundations.** The brand assets created and approved ("Brand inputs needed"), then written as tokens and guidelines.
3. **Technology check.** The candidate generation tools tested against the requirements before one is chosen ([ARCHITECTURE.md](ARCHITECTURE.md), "Technical recommendations").
4. **Presentations.** The specification, the master template, the approved example, the create-presentation skill and its checks.
5. **Documents.** The same for Word.
6. **Review and distribution.** The brand-review skill, packaging for the chosen channels, onboarding for the team, tested with people who aren't designers.
7. **After the MVP.** Recipes for the five core content types: pitch deck and client proposal first, then capabilities deck, project specifications and roadmap. Then the future capabilities, each when a need is shown.

## Future capabilities

- Recipes for the later candidates in "Content types": statements of work, reports, case studies and the rest.
- Native Google Slides and Google Docs output.
- Claude's own Slides and Docs, which export to `.pptx`, `.docx` and PDF.
- A dedicated PDF workflow, for deliverables the other two can't produce.
- Further formats: one-pagers, stationery, marketing collateral, spreadsheets.
- A browsable brand reference for people, generated from the foundations.

## Success criteria

- Given the required inputs, the create-presentation skill produces a 16:9 `.pptx` that uses only the approved typefaces, colors, logo files and template layouts, and opens in PowerPoint without errors.
- Given the required inputs, the create-document skill produces a US Letter `.docx` in which every paragraph and table uses a template style, and that keeps its design when a person adds a section.
- When a required input is missing, the agent asks for it or leaves a visible placeholder, and lists it at handover. It never makes one up.
- For a deliverable with more than a few slides or pages, the agent shows the outline and waits for approval before generating it.
- A PDF export of each example matches its source: layout, fonts, colors and page breaks.
- The same deck opened in PowerPoint and imported into Google Slides keeps its layout and slide size.
- brand-review flags an off-brand deliverable: a wrong typeface, an off-palette color, a stretched or recolored logo, a missing required section, overflowing text, a misnamed brand.
- Changing a token updates every template and package built after the change, with no edits by hand.
- A person who isn't a designer produces each MVP format on claude.ai without design help, and the result passes brand-review.
- The repository contains no client content, and every example uses made-up data.

## Open questions

- 🙋 Is the difference between a pitch deck and a capabilities deck right: a pitch deck for one client opportunity, a capabilities deck for any audience? (Assumption.)
- 🙋 Should the system track numbers (time from request to first draft, share of deliverables made through it), and with what targets?

## Out of scope

- Web applications, websites and product UI: the Archie product's interface, archie.com and archielabs.com.
- A database, API, server or web app for the system itself, unless a later phase requires one.
- Brand materials for Archie and Archie Core. They're separate brands.
- Storing, tracking or managing deliverables once they're made. Generated files stay out of the repository.
- Replacing a person's review before anything goes to a client.
