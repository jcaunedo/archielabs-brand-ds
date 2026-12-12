<!--
Created: Dec 02, 2026
Created by: Julio Caunedo
Last updated: Dec 12, 2026
Latest update: the icon set is Lucide, and the design system carries 60 of its icons ("Brand inputs needed"); the pitch deck's recipe is drafted as an outline, to be approved ("Content types"). Why: icons were the most visible gap in generated decks, and without a recipe Claude invents a deck's structure each time.
Recent updates: Earlier on Dec 12, a person on a slide of a deck came to be able to ask for another version, a dark one or a light one, and Claude replaces that slide in place ("Presentations"). On Dec 11, the logo covers were designed, and the single column, quote and closing patterns joined the reference set. The set has since grown to 37 content slides.
Scope: the whole Archie Labs Brand & Communications System, as an internal product: what it is, who it serves, what it produces, how people and AI agents use it, how it's checked and governed, and what the MVP includes. Format-level rules go in each format's SPEC.md, which this PRD links to.
Purpose: the foundation for every architecture and implementation decision in this repository. Nothing is built (foundations, the design system, skills, checks) before this PRD defines it.
-->

# Archie Labs Brand & Communications System

**Audience:** everyone at Archie Labs who requests or writes deliverables, the AI agents that produce them, and the system's maintainer.
**Description:** an AI-ready source of truth for the Archie Labs brand that turns its design standards into consistent, editable, branded business deliverables.
**Source:** this repository. How the parts fit together is in [ARCHITECTURE.md](ARCHITECTURE.md).
**Status:** Defined, not built. The brand foundations designed so far (colors, typography, spacing, radius, shadows, gradients, the logo and images) are in `foundations/` and `assets/` ("Brand inputs needed"). The design system, skills and checks don't exist yet.

---

## Purpose

Archie Labs is Archie's professional services arm: custom builds and consulting. Clients and prospects judge much of its work through deliverables: presentations, proposals, reports and documents. This system makes the Archie Labs standard the default for every one of them. Anyone at Archie Labs asks for a deliverable in plain words, and a person or an AI agent produces it on brand, well structured and editable, without a designer working on each one.

It's not a web application, a UI component library or a folder of templates. It's a set of standards that people and AI agents can read and apply, and the design system, skills and checks that put those standards to work. **The goal isn't only to standardize design. It's to make design standards executable by AI.**

ℹ️ Related: a summary for leadership is in the project brief, `documents/project-brief.md`, kept locally (ignored by Git). How the repository is organized is in [ARCHITECTURE.md](ARCHITECTURE.md), the design language in [DESIGN.md](DESIGN.md), and the reasons behind significant decisions in [DECISIONS.md](DECISIONS.md).

## Vision

Any request, such as "Create a 10-slide client presentation introducing Archie Labs, our capabilities, delivery methodology and proposed next steps", becomes a finished, editable deliverable that looks and reads like Archie Labs. The requester supplies the content and the intent. The system handles the design.

In practice, the system feeds, defines and guides how Archie Labs deliverables are generated on claude.ai. Its first job is the five deliverables Archie Labs makes for clients: pitch decks, capabilities decks, project specifications, roadmaps and client proposals ("Content types").

The approach mirrors Archie's own: clarity before code. Archie writes a blueprint before it generates an app. This system defines a deliverable's structure and message before anyone designs a slide.

## Business objectives

- **First, win clients:** communicate the value of what Archie Labs offers, present business opportunities, and turn prospects into clients. The MVP starts here ("MVP scope").
- Every Archie Labs deliverable reads as the same company, whoever made it.
- Anyone at Archie Labs can produce a professional deliverable without design skills or a designer's time.
- AI agents produce deliverables that follow the standards, instead of drafts a designer has to fix.
- Brand standards change in one place and reach every deck, document and output.

ℹ️ No metrics or targets are set. See "Success criteria" and Open questions.

## Who it serves

| Role | Who | Does |
| --- | --- | --- |
| Consumer | Consultants, delivery and project leads, business development, leadership | Supplies content, states the objective and audience, requests deliverables, reviews and sends them |
| Maintainer | Julio Caunedo, the designer responsible for the brand | Keeps brand definitions, design standards, the design system, skills, validation rules, versions and governance |
| AI agent | Claude, and other compatible AI environments where possible | Produces and reviews deliverables within the standards |
| Reader | Clients, prospects, partners, Archie leadership | Receives the deliverable. Rarely uses the system, but it's built for them in the end |

✅ **Resolved:** Julio Caunedo maintains the system. There are no approvers: what the maintainer designs is approved by default ("Governance and ownership").

Consumers never need to know how the system works inside. Maintenance and consumption are separate: a consumer asks for a deliverable and reviews it; only the maintainer changes the standards.

## What users need

- **Consumers:** to ask in plain words and get a deliverable they can send after a review; never to specify fonts, colors, margins or layouts; to see the brand (colors, typefaces, logos, examples) in one place, without opening the repository; to edit the result on claude.ai, or in PowerPoint or Word after an export, without breaking its design; to know what's missing or unconfirmed in a draft.
- **The maintainer:** one place to change a standard and have the design system, every skill and every check follow; a way to tell whether a deliverable meets the standards without reviewing each one by eye.
- **AI agents:** standards written as explicit rules with reasons and examples; specifications they can load for the format at hand; machine-readable values they use directly; a check to run on their own work.
- **Readers:** clear, credible, consistent deliverables that read well on screen, as a PDF and printed.

## Supported deliverables

### Formats

The system starts with three formats. Each inherits the shared brand foundations and adds its own format-specific standards.

- **Presentations:** Claude Slides decks on claude.ai, styled by the Archie Labs Design System ("Distribution and consumption"), exported to `.pptx` or PDF when needed. Specification: `deliverables/presentations/SPEC.md`.
- **Documents:** Claude Docs on claude.ai, exported to Word (`.docx`) or PDF when needed. Specification: `deliverables/documents/SPEC.md`.
- **PDF:** a distribution and publishing format, exported from a finished presentation or document. Specification: `deliverables/pdf/SPEC.md`.

✅ **Resolved:** for now, the system makes no PowerPoint or Word files of its own: no `.potx` or `.dotx` templates, and no code that fills them. Decks are Claude Slides and documents are Claude Docs, both made on claude.ai, where the team works. Native Office templates move to "Future capabilities".

ℹ️ The three SPEC.md files are written in the MVP ("MVP scope"). Each is started when the first rule of its format is designed, and grows as the rest are. Until a SPEC.md defines a rule, the rules below are the authority.

The requester chooses the format for each deliverable.

✅ **Resolved:** presentations use **16:9 widescreen**, the standard size PowerPoint and Google Slides both start with, and the system's default format. No other slide size is supported. A Claude Slides deck is 16:9 by default, on a 1920 × 1080 px canvas. Slide layouts are designed once for 16:9, so a deck looks the same in either tool and doesn't reflow when it moves between them.

~~✅ **Resolved:** documents use **portrait US Letter**, so they print and read like a normal document. A4 isn't supported.~~ ✅ **Resolved:** documents are Claude Docs, which set no page size. A document's Word or PDF export uses Docs' own page size. US Letter applies again if documents move to Word templates.

⚠️ **Constraint:** Claude Docs takes no design system. A doc's body and heading fonts come from Docs' own list, its text colors from five set colors (red, yellow, green, teal, purple), and it has no page design of its own.

✅ **Resolved:** documents are brand-light for now. They follow the Archie Labs structure, voice and content rules, use the fonts from Docs' list closest to the brand's, and carry no brand colors. This is revisited when Claude Docs can take a brand.

✅ **Resolved:** **PDF is the main way deliverables are shared,** so every deliverable is designed to work as a PDF:

- Nothing that carries meaning relies on animations, transitions or video.
- Content never lives only in speaker notes.
- Fonts are embedded.
- Links and the table of contents still work in the PDF.

ℹ️ A deck exported to `.pptx` opens in PowerPoint and Google Slides. A doc exported to Word opens in Word and Google Docs, and can be copied to Google Docs directly. The system doesn't produce native Google files ("Future capabilities").

⚠️ **Gap:** how faithful and how editable a deck's `.pptx` export is, and which page size a doc's exports use. Both are checked before the MVP's formats are specified ("Roadmap").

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

The MVP's examples are a pitch deck and a client proposal ("MVP scope"). Recipes for all five follow right after the MVP, starting with those two.

⚠️ **Pending:** the pitch deck's recipe is drafted as an outline, its sections and slides proposed, to be approved: [deliverables/presentations/recipes/pitch-deck.md](deliverables/presentations/recipes/pitch-deck.md). It lists the slides it needs that the reference set doesn't have yet (process, case study, next steps, executive summary, team).

Later candidates, each added when the need shows: statements of work, discovery and findings reports, status reports, workshop decks, case studies, executive summaries, one-pagers, investor presentations, white papers, business reports, internal communications, marketing collateral, business stationery, branded spreadsheets.

Adding a format or a content type must not require restructuring the repository: a new format is a new module under `deliverables/`, and a new content type is a new recipe in an existing one.

## How a deliverable gets made

The same workflow for an AI agent and, where it applies, a person working by hand:

1. **Understand the request.** What's being asked for, from what content.
2. **Identify the deliverable.** Its format, content type, purpose and audience. The agent asks when one of these can't be told from the request.
3. **Load the standards.** The brand foundations, the format's specification and, once they exist, the content type's recipe.
4. **Gather inputs.** The agent asks for anything required that's missing: the client, the objective, the facts, the numbers, the dates.
5. **Agree the outline.** The agent proposes the structure and each section's key message, and marks which content comes from the inputs and which it drafted. The requester edits and approves it. A short deliverable the requester has already outlined skips this step.
6. **Select layouts.** The agent picks layout patterns from the specification and the design system by what each piece of content has to communicate, not one structure for every deck.
7. **Generate.** The agent builds a deck as a Claude Slides deck with the Archie Labs Design System, or a document as a Claude Doc.
8. **Render and inspect.** Where rendering is available, the agent looks at every slide or page of the result.
9. **Validate and correct.** The agent runs the checks ("Quality assurance") and fixes what fails. What it can't confirm stays as a visible placeholder.
10. **Deliver.** The agent hands over the deck or doc, an export (`.pptx`, `.docx` or PDF) when asked, and a list of placeholders and anything it couldn't confirm. The requester reviews it and sends it. The agent never sends anything outside Archie Labs.

## Functional requirements

### Brand foundations

- One shared source of truth for the brand: identity, logo variants and usage, color palette and the combinations to use, typography and hierarchy, spacing, composition and alignment, layout grids, graphic elements, iconography, photography and illustration, data visualization, voice and tone.
- Values that tools consume directly (colors, type, spacing, grids) are machine-readable. Rules that need judgment (composition, imagery, voice) are written guidelines with examples and counterexamples.
- A definition that doesn't exist yet is marked to be defined, never filled with a guess.
- The Archie Labs Design System, a claude.ai artifact, is both the brand guide people browse and the source every deck takes its styles from: colors and the combinations to use, typography, logos and other assets, and the examples. It's published from the foundations, the assets and the examples, and never edited by hand, so it can't drift from them ("Distribution and consumption").

### Presentations

The presentation specification defines: slide dimensions, margins and grid; typography hierarchy; content density; titles and subtitles; background treatments; logo position; page numbers; headers and footers; image placement; chart, table and diagram styling; alignment and composition; narrative and presentation structure.

It supports these layout patterns: cover, agenda, executive summary, section divider, single column, two columns, image and text, comparison, key metrics, chart or table, process or workflow, timeline or roadmap, case study, quote, closing.

✅ **Resolved:** the footer and page numbers are designed: the logo on the left; the section name, a divider and the page number on the right ([deliverables/presentations/SPEC.md](deliverables/presentations/SPEC.md), "Footer"). The rest of the list above is still to define there.

✅ **Resolved:** the cover and the section divider are designed: five cover styles (Light the default) and four divider styles (A the default), each in four section accents, as Figma components and as the design system's `SlideCover` and `SectionDivider` components. Thirty-three designed content slides are the reference set new slides take their composition from, as images in the design system and as HTML in three layout components, `ContentSplit`, `ContentDark` and `ContentLight` ([deliverables/presentations/SPEC.md](deliverables/presentations/SPEC.md), "Cover", "Section divider", "Content slides: the reference set" and "Content slide layouts"). The timeline or roadmap pattern is one of them (slide 19); agenda, executive summary, quote and the other patterns above have no design yet.

✅ **Resolved:** the single column and quote patterns have their references: slide 26 of the set, and slides 27 to 30, a quote on `denim-950`, the spectrum, `amethyst-950` and white ([deliverables/presentations/SPEC.md](deliverables/presentations/SPEC.md), "Content slides: the reference set").

✅ **Resolved:** the agenda pattern has its reference: slide 22 of the set, four numbered sections split by thin lines ([deliverables/presentations/SPEC.md](deliverables/presentations/SPEC.md), "Content slides: the reference set").

✅ **Resolved:** the closing pattern is the Thank you slide: the logo, "Thank you", the presenter's name and contact, and the website, in the cover's Light, Dark and Spectrum 1 backgrounds, as the design system's `SlideThankYou` component ([deliverables/presentations/SPEC.md](deliverables/presentations/SPEC.md), "Thank you"). The presenter's details are asked for, never guessed.

✅ **Resolved:** the design system tells claude.ai how to build each pattern so Claude Slides draws it: gradient text, the divider numbers as images, mesh backgrounds as images ([deliverables/presentations/SPEC.md](deliverables/presentations/SPEC.md), "Building slides in Claude Slides").

✅ **Resolved:** in a deck on claude.ai, a person on a slide can ask for a new design without naming one: "another version", "refresh", "swap design", "convert to dark", "make it light". Claude replaces that slide in place and keeps its content. Another version is the next reference with the same purpose, in turn; dark and light keep the composition on a background picked at random from the brand's dark or light set. Each slide names its reference in a `data-ref` attribute so Claude can tell which design it has ([deliverables/presentations/SPEC.md](deliverables/presentations/SPEC.md), "Changing a slide's design on request").

A deck uses the design system's colors, fonts and assets, never values of its own, so a brand change in the design system reaches every new deck. It stays editable on claude.ai, and in PowerPoint or Google Slides after an export.

### Documents

The document specification defines, within what Claude Docs offers: the fonts from Docs' list; cover page; heading hierarchy; body text; paragraph spacing; lists; tables; callouts; images and captions; headers and footers; page numbers; executive summary; table of contents; references; appendices; confidentiality notice.

A doc uses Docs' own headings, lists, tables and table of contents, so it keeps its structure when someone edits it, and the table of contents stays current.

### PDF

- A PDF is exported from its presentation or document, so it matches its source exactly.
- The PDF rules under "Formats" apply to every PDF.

### AI skills

Team members produce deliverables through natural language requests, with three initial skills:

- **create-presentation:** produces a branded Claude Slides deck, with the Archie Labs Design System, from the requester's content, objective, audience and intent.
- **create-document:** produces a Claude Doc with the Archie Labs structure, voice and content rules.
- **brand-review:** checks a generated or existing deliverable against the brand standards and the format's specification, and reports what fails and how to fix it.

Every skill reads the shared foundations and specifications. No skill keeps its own copy of a brand rule. A new skill is added only when there's a demonstrated need.

### Distribution

- The Git repository is the authoritative source of truth.
- Consumers reach the system where they already work, through shared skills and the Archie Labs Design System on claude.ai, without cloning the repository.
- Sharing the repository doesn't make its contents available to every AI environment. Each environment gets the system through a distribution mechanism that's tested in it ("Distribution and consumption").

## Design requirements

- **Tokens in the design system's format.** The foundations' values are stored in `foundations/tokens.json` exactly as the Archie Labs Design System reads them: each family a list of `{name, value, usage}` entries, the colors in one list with the roles as aliases of palette tokens (`"{denim}"`), and type as font families and text styles. The file is committed, so the Design System can read it from the repository on GitHub.
- **Explicit units.** Every length carries its unit: pixels, on Claude Slides' 1920 × 1080 canvas.

✅ **Resolved:** the foundations' values are stored in the design system's own format and units, so the design system is published from them as they are. Format-agnostic tokens in points, converted on publishing, were the other option: decks are the only consumer of the values for now, and a conversion is one more place for a value to drift.

✅ **Resolved:** the token file is committed in `foundations/`, not kept in the ignored `output/` folder, so the Design System's Sync from GitHub can read it.

- **No invented standards.** Colors, typefaces, logos and visual standards come only from the brand's source, designed in Figma. A missing definition is marked to be defined.
- **Shared foundations, format-specific adaptations.** A slide and a document page express the same brand differently. Each format's specification adapts the foundations without redefining them.
- **Consistency without rigidity.** Layouts are chosen by what the content has to communicate. The standards set the boundaries. Agents apply professional judgment within them.
- **Same bar for every deliverable.** An internal memo meets the same quality bar as a client proposal.
- **Accessible.** Text contrast, reading order, alt text for meaningful images, and color never used as the only way to convey meaning. The accessibility guideline sets the specifics.

The overall design language is in [DESIGN.md](DESIGN.md).

## AI generation requirements

- **Apply the standards without being asked.** The requester never has to specify typography, colors, margins or layout.
- **Never redefine a standard.** An agent that finds a standard that doesn't fit a request says so. It doesn't work around the standard.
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
| Works in | This repository, with Claude Code | Claude on claude.ai. PowerPoint or Word only to edit an export |
| Gets the system through | The repository itself | Shared skills and the Archie Labs Design System |
| Changes | Standards, the design system, skills, checks | Nothing in the system. Only their own deliverables |

✅ **Resolved:** the MVP supports ~~three~~ two channels:

- **Claude on claude.ai, in the Archie team workspace,** for consumers, leadership included: the skills are shared with the organization, so anyone can ask for a deliverable in the claude.ai web, desktop or mobile apps. This is the main channel, because the team works on claude.ai, not in Claude Code.
- **Claude Code,** for the maintainer, working in this repository.
- ~~**Native Office templates,** for anyone who builds a deliverable by hand in PowerPoint or Word.~~ Not for now: they come with native Office templates ("Future capabilities").

Other AI environments that can load the same skills and standards come later.

⚠️ **Constraint:** a skill on claude.ai can't read this repository. Everything a skill needs there (specifications, recipes, checks) travels inside the skill's package. The brand's values reach decks through the Archie Labs Design System, built from the repository: its Sync from GitHub reads `foundations/` and `assets/` through the GitHub connector, and Claude Code can publish the same files.

Each skill shared outside the repository is packaged with the foundations and specifications it needs, generated from the repository. It's never edited by hand, so the repository stays the only source.

**The Archie Labs Design System** is where people see the brand and where decks get it: a claude.ai artifact made from the Design System type, shared in the Archie team workspace and set as the default design system for decks, so every Claude Slides deck uses it without being asked. It's published from the repository and republished at the same link whenever the foundations, assets or approved examples change. It shows and carries the brand; it never defines it. A value changes in `foundations/`, never in the artifact.

✅ **Resolved:** the brand guide is a claude.ai artifact, part of the MVP. It isn't Storybook or a hosted site: the team already works on claude.ai, and the repository keeps no web tooling ("Out of scope").

✅ **Resolved:** the brand guide is the Archie Labs Design System artifact. One artifact both shows the brand to people and styles every deck, so the two can't disagree.

⚠️ **Gap:** whether the organization can set the Archie Labs Design System as the default for everyone's decks, or each person sets it. Checked before the MVP's formats are specified ("Roadmap").

## Quality assurance

Every deliverable is checked for:

- Brand compliance: the brand's typefaces, colors and logo usage.
- Layout: consistency, alignment, spacing and visual hierarchy.
- Content density: no overcrowded slides or pages.
- Text overflow and clipping.
- Image quality, and chart and table readability.
- Accessibility.
- Native editability: real text, lists and tables, not pictures of text. Decks use the design system's styles, never values of their own.
- Exports: a `.pptx`, `.docx` or PDF export opens without errors or repair prompts.
- Content completeness: every required section present, every placeholder listed.

Checks a program can make (fonts, colors, slide size, required sections, overflow, exports) are automated, and never left to AI judgment alone. Checks that need an eye (hierarchy, composition, image quality) combine AI visual review of rendered pages with the requester's review. A generated deliverable is rendered and inspected whenever rendering is available.

## Governance and ownership

- **One source of truth.** Every standard is defined once. The design system, skills and packages are built from it or point to it, and never duplicate it.
- **Specifications before implementation.** A design system change, recipe or skill is built only after its specification exists.
- **Changes are recorded.** A change to a brand standard is recorded in [CHANGELOG.md](CHANGELOG.md). It needs no approval, and neither does a new deliverable type (a format or content-type recipe). Each individual deliverable is still reviewed and sent by its requester ("How a deliverable gets made"). A decision someone might reopen gets its reason in [DECISIONS.md](DECISIONS.md).
- **Versioned.** The system has a version, and each release is tagged ([CONVENTIONS.md](CONVENTIONS.md), "Versioning"). Packaged skills and the published design system carry the version they were built from.

✅ **Resolved:** there's no approval process. What the maintainer designs in Figma (colors, typography, tokens, logos, images) and new deliverable types are approved by default. The review by two approvers, Julio Caunedo and Albert Santalo, was dropped.

✅ **Resolved:** Albert Santalo provides and keeps the approved clauses for statements of work. A new clause, or a change to one, needs Albert's approval before any deliverable uses it. When a statement of work needs a term no approved clause covers, the agent leaves a visible placeholder and says the clause needs Albert's approval.

## Brand inputs needed

✅ **Resolved:** Archie Labs has its own brand identity, separate from Archie's. Its foundations are its own, and nothing is taken from the Archie brand.

ℹ️ The Archie Labs brand is designed in Figma, and what's designed there is approved by default ("Governance and ownership"): the colors, typography, spacing, radius, shadows and gradients in `foundations/tokens.json`, and the logo and image files in `assets/`.

ℹ️ The maintainer designs the brand in Figma: colors, typography, assets and example slides. Its values and assets come into the repository from there.

Below, what's marked ✅ is designed. Anything else, and what a ⚠️ names, is still to define. None of it will be invented.

- **Logo:** files for every variant (full, mark, light and dark backgrounds), clear space and minimum size, and misuse examples.

  ✅ **Resolved:** the seven variants of the full logo and the mark are in `assets/`. The full logo: the default (dark gray wordmark, red badge), white with a red badge, all white, all red, all black, and two with a gradient wordmark (red badge, dark badge). The mark: the "A" on its own, in an angular gradient of the four main colors, with the same stops as the `gradient/spectrum/logo` style (`archielabs-mark.png`). The files are SVG and PNG; the two gradient logos and the mark are PNG only, because SVG has no angular gradient. Their source is `archielabs-brand.ds`, Logos page, one component each. ⚠️ Some of the logo's colors aren't in the palettes being designed: its red, #D8402F (pomegranate's main color is #CD0004), and three colors of the gradient wordmark (#7932E5, #E60034, #EE4F4A), whose gradient isn't the one the mark uses. ⚠️ Still to define: when each variant is used, clear space, minimum size and misuse examples.

  ✅ **Resolved:** the logo covers are designed: the full logo centered on each of 20 brand gradients, 1920 × 1080, in `assets/logo-covers/` (Figma's Logo Covers page). The logo's color follows the background: the gradient logo on the neutral gradients, black on the soft ones, white on the rest. ⚠️ Which deliverables use them, and how, is still to be defined.

- **Color:** the palette with exact values, the combinations to use, and a chart palette.

  ~~✅ **Resolved:** the four main colors are designed in Figma: #0F9EFE, #1866F7, #AD16DB and #EE221B, each with a 50–950 scale (`archielabs-brand.ds`, Color page and `primitives`).~~ ✅ **Resolved:** the four main colors are #0F9EFE (cerulean 500), #1866F7 (denim 600), #9200BA (amethyst 700) and #CD0004 (pomegranate 600), each in a 50–950 scale (`archielabs-brand.ds`, Color page and `primitives`). Amethyst and pomegranate moved to darker steps of the scales they had; #AD16DB and #EE221B stay in them, at 600 and 500. Their names (cerulean, denim, amethyst, pomegranate) are the nearest names from Name That Color (chir.ag), given for the first main colors. Combinations and the chart palette are still to be defined.

  ✅ **Resolved:** the semantic color roles are in the same file's `semantic` collection, following archielabs.ds's tone model: `colors/tone/*` with brand (denim), accent (amethyst), emphasis (cerulean), highlight (pomegranate), neutral (gray), info (cerulean) and destructive (pomegranate); `colors/foreground/*` for text; `colors/background/*` for surfaces, with `colors/card/*` following it. Each core family's base variable carries its usage: brand for core identity (primary brand expression and key interactions), accent for complementary identity (supporting colors, secondary expression), emphasis for visual distinction (elements needing prominence or differentiation), highlight for selective attention (occasional highlights, special features, decorative elements), neutral as the UI foundation (backgrounds, surfaces, text, borders). ⚠️ success and warning wait for green and amber palettes, which don't exist yet. ⚠️ highlight and destructive share pomegranate, so a highlight and an error look the same; and info shares cerulean with emphasis. ⚠️ Since amethyst moved to step 700, `accent` and `accent/prominent` are the same color, #9200BA.
- **Typography:** typefaces and their licenses (use in Claude Slides, embedding in exported PDFs and Office files), how they behave in Google Slides, and the closest fonts Claude Docs offers ("Formats").

  ✅ **Resolved:** the typeface is Geist. In Figma, the 60 text styles (12 sizes, each in 5 weights) take their font, weight, size, line height and paragraph gap from the type variables, and the Typography page shows each one with its specs. ⚠️ Still to confirm: Geist's license for each use, and the closest font Claude Docs offers. The weights between the standard ones (350, 450, 550, 650) need Geist loaded as a variable font. ⚠️ `paragraph-gap/5xl` is 24 px, between 36 (`4xl`) and 64 (`6xl`): to confirm.
- **Imagery and illustration:** style, sources and licensing.
- **Icons and graphic elements:** the icon set and any brand shapes or patterns.

  ✅ **Resolved:** the icon set is Lucide ([lucide.dev/icons](https://lucide.dev/icons/)), as the Figma references already use; how a slide writes one is in [deliverables/presentations/SPEC.md](deliverables/presentations/SPEC.md), "Building slides in Claude Slides". ✅ **Resolved:** the design system carries 60 of them, as its `Icons` component; the list is `design-system/icons.json`.

  ✅ **Resolved:** three mesh gradient images, `archielabs-gradient-mesh-1.png` to `-3.png` in `assets/`, each 1920 × 1080. The other 23 gradients are tokens, from Figma's paint styles. ⚠️ The six `gradient/neutral/*` styles use colors outside the palette (#E2E2E2, #111B28, #131313 and others), not linked to the color variables as the other gradients are. ⚠️ Still to define: the icon set, and any other shapes or patterns.
- **Voice and tone:** how Archie Labs sounds, by audience.
- **Standard text:** the confidentiality notice, standard disclaimers and statement-of-work clauses (Albert Santalo).
- **Reference material:** current Archie Labs deliverables to audit, and content cleared for use in examples.

## MVP scope

1. The brand foundations.
2. The Archie Labs Design System: a claude.ai artifact that shows the foundations, assets and examples, and styles every deck.
3. The core repository documentation.
4. The presentation specification.
5. The document specification.
6. One presentation example, as a Claude Slides deck.
7. One document example, as a Claude Doc.
8. The create-presentation skill.
9. The create-document skill.
10. The brand-review skill.
11. A basic validation workflow.
12. Onboarding and distribution instructions for the team.

The MVP doesn't implement every content type. It proves the two formats end to end.

✅ **Resolved:** the presentation example is a pitch deck, and the document example is a client proposal, both with made-up client data. They're the two deliverables that present a business opportunity and turn a prospect into a client, the system's first objective ("Business objectives").

## Roadmap

1. **Specifications and setup.** This PRD, the core documentation, the repository restructured for its purpose.
2. **Brand foundations.** The brand assets created ("Brand inputs needed"), then written as tokens and guidelines, and published as the Archie Labs Design System. It adds each example as phases 4 and 5 produce it.
3. **Platform check.** What Claude Slides, Claude Docs and the Design System artifact can and can't do, tested against the requirements: the design system as everyone's default, the fidelity of exports (`.pptx`, `.docx`, PDF, fonts), and import into Google Slides ([ARCHITECTURE.md](ARCHITECTURE.md), "Platform check").
4. **Presentations.** The specification, the design system's slide patterns, the example, the create-presentation skill and its checks.
5. **Documents.** The specification, the example, the create-document skill and its checks, in Claude Docs.
6. **Review and distribution.** The brand-review skill, packaging for the chosen channels, onboarding for the team, tested with people who aren't designers.
7. **After the MVP.** Recipes for the five core content types: pitch deck and client proposal first, then capabilities deck, project specifications and roadmap. Then the future capabilities, each when a need is shown.

## Future capabilities

- Recipes for the later candidates in "Content types": statements of work, reports, case studies and the rest.
- Native Office templates (`.potx`, `.dotx`) and the code that fills them: branded PowerPoint and Word files, and templates for anyone working by hand. A first technology check of this path is recorded in [DECISIONS.md](DECISIONS.md).
- Fully branded documents, once Claude Docs can take a brand, or through Word templates.
- Native Google Slides and Google Docs output.
- ~~Claude's own Slides and Docs, which export to `.pptx`, `.docx` and PDF.~~ Now the MVP's formats ("Formats").
- A dedicated PDF workflow, for deliverables the other two can't produce.
- Further formats: one-pagers, stationery, marketing collateral, spreadsheets.
- ~~A browsable brand reference for people, generated from the foundations.~~ Moved to the MVP as the brand guide ("MVP scope").

## Success criteria

- Given the required inputs, the create-presentation skill produces a 16:9 Claude Slides deck that uses only the Archie Labs Design System's typefaces, colors and logo files.
- Given the required inputs, the create-document skill produces a Claude Doc that follows its content type's structure, uses the agreed fonts from Docs' list, and keeps its structure when a person adds a section.
- When a required input is missing, the agent asks for it or leaves a visible placeholder, and lists it at handover. It never makes one up.
- For a deliverable with more than a few slides or pages, the agent shows the outline and waits for approval before generating it.
- A PDF export of each example matches its source: layout, fonts, colors and page breaks.
- A deck's `.pptx` export opens in PowerPoint and in Google Slides with its layout and slide size.
- brand-review flags an off-brand deliverable: a wrong typeface, an off-palette color, a stretched or recolored logo, a missing required section, overflowing text, a misnamed brand.
- Changing a token reaches every deck made after the design system is republished, with no edits by hand.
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
