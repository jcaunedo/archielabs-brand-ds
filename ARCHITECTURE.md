<!--
Created: Dec 02, 2026
Created by: Julio Caunedo
Last updated: Dec 12, 2026
Latest update: `assets/icons/lucide/` holds the 60 Lucide icons the design system carries, listed in `design-system/icons.json`; the build writes them into the `Icons` component. `deliverables/presentations/recipes/` exists, with the pitch deck's recipe as a draft outline.
Recent updates: Earlier on Dec 12, `validation/design-system-agent/` and `scripts/agent_check.py` added the design system agent check: a fresh agent that reads only the published design system answers a deck author's questions, graded against SPEC.md. On Dec 11, `assets/logo-covers/` came to hold the 20 logo covers from Figma's Logo Covers page, published as the design system's LogoCovers group.
Scope: how this repository is organized and how its parts (foundations, guidelines, deliverable modules, the design system, skills, validation, distribution) work together.
Purpose: let anyone, person or agent, find where a thing lives and what it depends on, and add a format or content type without restructuring the repository.
-->

# Architecture

What the system must do is in [PRD.md](PRD.md). This file covers how the repository delivers it.

## Structure

The repository is organized around shared foundations and one module per deliverable format. Folders marked *planned* don't exist yet. Each is created when its first real content arrives, never as an empty placeholder.

```text
archielabs-brand-ds/
├── README.md            What the system is, and how to use it
├── PRD.md               What the system must do: the authority
├── CLAUDE.md            How Claude works in this repository
├── DESIGN.md            The design language and the rules to protect
├── CONVENTIONS.md       Naming, units, files, versions, writing
├── ARCHITECTURE.md      This file
├── DECISIONS.md         Why significant decisions were made
├── CHANGELOG.md         What changed in each version
│
├── documents/           Project documents for people: briefs, proposals for the team. Local only, ignored by Git
├── explorations/        Index of claude.ai artifacts used to explore ideas. Local only, ignored by Git
│
├── foundations/         Brand values, machine-readable, from Figma
│   ├── README.md            The brand book the design system opens with
│   └── tokens.json          Colors, type, spacing, radius, shadows, gradients (format: PRD.md, "Design requirements")
├── assets/              Logo and image files, from Figma, and the icons. Planned: fonts
│   ├── icons/lucide/        The 60 Lucide icons the design system carries, Lucide's own SVG files unchanged, with its license
│   ├── logo-covers/         The logo centered on each brand gradient, one image per gradient (PNG)
│   ├── slide-parts/         Pieces Claude Slides can't draw: the outlined divider numbers (SVG)
│   └── slide-references/    Images of the designed covers, dividers and content slides (PNG)
├── design-system/       The design system's own files: components, asset group READMEs, the asset index (assets.json), the icon list (icons.json)
│   └── partials/            CSS shared by several component previews, written into each at build
├── guidelines/          planned: written rules that need judgment
│   ├── visual-identity.md, composition.md, imagery.md
│   ├── data-visualization.md, accessibility.md
│   └── voice-and-tone.md
├── deliverables/        One module per format
│   ├── presentations/
│   │   ├── SPEC.md          Format rules and slide patterns, for Claude Slides (footer, lists, cover, divider, reference set)
│   │   ├── recipes/         One per content type: pitch-deck.md (draft); capabilities deck… planned
│   │   └── examples/        planned: reference decks: link and PDF export
│   ├── documents/       planned: the same for Claude Docs
│   └── pdf/
│       └── SPEC.md          planned: export rules
├── skills/              planned: create-presentation, create-document, brand-review
├── validation/          Automated checks. Planned: checks on decks and docs
│   └── design-system-agent/ Questions a deck author asks, to test what an agent finds in the published design system
├── scripts/             design_system.py builds the design system; agent_check.py runs the agent check. Planned: packaging skills
└── output/              Exports made while maintaining the system. Ignored by Git
```

ℹ️ This refines the starting structure in the project's brief. The changes:

- **`skills/` at the root, not `.claude/skills/`.** Skills are a product the system ships to consumers, packaged for claude.ai and other environments. In this repository `.claude/` holds each person's local Claude Code setup and is ignored by Git. Claude Code reaches the skills through links, one per skill, in `.claude/skills/` ("Distribution").
- **`documents/` and `explorations/` kept.** They hold project material for people (the brief) and the index of explorations. Neither is part of what the system ships. Both are ignored by Git and kept locally: `documents/` can hold client material, and each maintainer keeps their own explorations index.
- **No `templates/` or `generator/` folders.** Decks are Claude Slides and documents are Claude Docs ([PRD.md](PRD.md), "Formats"), so there are no Office templates to keep and no code that fills them. They come back only with native Office templates ("Future capabilities").

## How the parts work together

Each layer reads the one before it and never copies it:

1. **Foundations** define the brand's values once: colors, type, spacing, radius, as tokens.
2. **Guidelines** say how to use them where a rule needs judgment: composition, imagery, voice, data visualization, accessibility.
3. **Each format's SPEC.md** adapts foundations and guidelines to its format (slide patterns for Claude Slides, structure and fonts for Claude Docs). It refers to token names, never to raw values.
4. **The Archie Labs Design System** is the foundations, assets and examples published as a claude.ai artifact. It's the brand guide people browse, and the design system every Claude Slides deck takes its colors, fonts and assets from.
5. **Recipes** give each content type its purpose, inputs, sections in order and the slide patterns it uses.
6. **Skills** are the interface for people and agents. They read the PRD rules, the specification and the recipe, gather inputs, agree the outline, build the deck or doc, and run the checks.
7. **Validation** checks the output: automated checks first, then AI review of the rendered slides or pages.
8. **Distribution** publishes the design system and packages the skills for claude.ai, built from the repository.

A brand change follows the same path: the token changes in `foundations/`, the design system is republished, and the next deck uses it. Decks made before keep their copy of the design system's values.

## Distribution

- **Claude Code (maintainer):** works in the repository directly. Each skill in `skills/` is linked into `.claude/skills/` locally.
- **The Archie Labs Design System (everyone):** `foundations/`, `assets/` and the examples, published as a claude.ai artifact made from the Design System type, at the same link each time, stamped with the system's version. Either the Design System's own Sync from GitHub reads the committed files, or a script in `scripts/` publishes them, as Claude Code did for the test ("Platform check"). It's shared in the Archie team workspace and set as the default design system for decks.
- **Skills on claude.ai, in the Archie team workspace (consumers, the main channel):** a script in `scripts/` packages each skill with the specification, recipes and checks it needs, stamped with the system's version. The package is generated, never edited by hand, and shared with the organization. claude.ai can't read this repository, so the package and the design system are all a skill has.

✅ **Resolved:** the design system is built from the repository by `scripts/design_system.py` and published from Claude Code with the claude.ai artifact tools: build, upload the pictures it lists, record them, write the index from the live one, publish (CLAUDE.md, "Commands"). The Design System's own Sync from GitHub stays untested ("Platform check").

⚠️ **Gap:** the packaging scripts for skills wait on the platform check ("Platform check").

## Technical recommendations

ℹ️ Recommendations, not decisions. Each one is tested in the platform check before it's adopted, and the result is recorded in [DECISIONS.md](DECISIONS.md).

**Presentations: Claude Slides with the design system.** A deck is HTML on a 1920 × 1080 px canvas. It takes its colors, type and assets from the design system's tokens, as CSS variables, and its fonts from Google Fonts or the design system's font files. A slide never writes a value the design system doesn't define ([DESIGN.md](DESIGN.md), "Rules to protect").

**Documents: Claude Docs.** A doc is written through Claude's Docs connector: headings, lists, tables and a table of contents that stays current. Its brand is limited to a body and a heading font from Docs' list ([PRD.md](PRD.md), "Formats").

**Tokens.** `foundations/tokens.json` is in the exact shape the Design System artifact reads, so it's published as it is, and its Sync from GitHub copies it. Every family but `type` is `{"tokens": [{name, value, usage}]}`. `color` adds `themes` and keeps the palette and the roles in one list, the roles as aliases (`"{denim}"`) of palette tokens, as in Figma. `type` holds the font families (Geist, from Google Fonts, so there are no font files) and the 55 text styles in 11 groups. Families the page doesn't define (`fontSize`, `lineHeight`, `paragraphGap`, `listGap`, `opacity`, `fontWeight`, `gradient`) are its "other" families: plain CSS values, each shown as a section of its own. A W3C Design Tokens file, where names map to values, shows empty. Lengths are in px. The file is written one token per line, so a change reads as a one-line diff ([PRD.md](PRD.md), "Design requirements"; [DESIGN.md](DESIGN.md), "The token file keeps the design system's shape and Figma's aliases").

**From Figma.** The maintainer designs the brand in Figma ([CLAUDE.md](CLAUDE.md), "Project"). Its variables and assets are read with the Figma tools and written into `foundations/` and `assets/`. Slide frames in Figma are 1920 × 1080, Claude Slides' own canvas, so values carry over without conversion. A fill that CSS can't express, such as the shader behind the mesh gradients, comes over as an image: a 1920 × 1080 PNG in `assets/`, named after its style (`archielabs-gradient-mesh-1.png`). It's rendered from a screenshot of a rectangle that has the style, because Figma's asset export returns a blank image for a shader fill. A logo comes over as an SVG and a PNG at its designed size, on a transparent background, named after its component ([CONVENTIONS.md](CONVENTIONS.md), "Files and folders"). The PNG is a screenshot of the component on its own. The SVG is the Figma tools' asset export, which adds the page's background as a rectangle; that rectangle is removed. A logo filled with an angular gradient, like the two gradient logos and the mark, is PNG only: SVG has no angular gradient, and the export writes it as a CSS fill that only browsers draw.

**The design system is built from the repository.** Everything the Archie Labs Design System holds has its source here, so it can be rebuilt with no access to Figma. `scripts/design_system.py build` assembles the artifact's `project/` folder in `output/design-system/`: its `README.md` from `foundations/README.md`; `tokens.json` from `foundations/tokens.json`; `slides.md` from the presentation SPEC.md (with the intro in `design-system/slides-intro.md`, links to repository files made plain text, links to Figma kept); and the components and asset group READMEs from `design-system/`, with the `Icons` component's list and preview written in from `design-system/icons.json` and the SVG files in `assets/icons/lucide/` (each icon's markup on one line, without Lucide's license comment and class). The pictures are `assets/` (logos and mesh images), `assets/slide-parts/` (the outlined divider numbers, SVG, which Claude Slides can't draw as text) and `assets/slide-references/` (1920 × 1080 PNGs of the designed covers, dividers and content slides, with generic text in place of any client's). `design-system/assets.json` lists each picture's group, order, source and upload; a picture whose file changed since its upload is listed to upload again. Component previews name pictures as `{{blob:<Group>/<file>}}`, which the build replaces with the upload's address. Claude Code then publishes the folder with the claude.ai artifact tools ("Distribution").

What's in Figma is approved by default ([PRD.md](PRD.md), "Governance and ownership"), so a sync brings it over as it is: `foundations/tokens.json` from the variables and styles, checked against them, and the files in `assets/` from the components and styles.

**Validation.** Automated checks read what a deck or doc is made of: a slide's colors, fonts and sizes against the tokens, slide size, required sections from the recipe, text below the size floor, the brand's name. AI review covers what code can't judge, from the rendered slides or pages.

**The design system agent check.** Before a deck exists, a second check tests the design system itself: a fresh agent that reads only the files the design system publishes answers about 20 questions a deck author asks (which slide, how to build it in Claude Slides, which token, what "another version" does, what isn't designed), and `scripts/agent_check.py` grades the answers against SPEC.md. Its questions are committed in `validation/design-system-agent/`, with the README that says how to run and keep them; its working files stay outside the repository, and its reports are private. It tests what an agent can find, not how a deck renders.

**Environment.** Scripts in Python 3, standard library only, so they run with no install. No web application, database, API or server.

## Platform check

**Partly run.** It replaces the technology check of Office templates, which stopped when decks moved to Claude Slides; its results are recorded in [DECISIONS.md](DECISIONS.md). What it must prove:

1. The Archie Labs Design System can be set as the default for everyone's decks in the organization, or each person can set it.
2. A deck built with it uses only the design system's colors, fonts and assets, at 16:9.
3. A deck's `.pptx` export opens in PowerPoint without repair prompts, keeps its layout and fonts, stays editable, and imports into Google Slides at 16:9.
4. A deck's PDF export matches the deck, with fonts embedded.
5. A doc's Word and PDF exports keep its structure and table of contents, and which page size they use.
6. The brand fonts can be used in Claude Slides and embedded in exports under their licenses.
7. A skill shared with the organization can guide Claude to build a deck with the design system and a recipe, with nothing but its package.
8. The Design System's Sync from GitHub builds the system from the committed `foundations/` and `assets/`, logos included, and a re-sync keeps its link.

ℹ️ **First result (Dec 02, 2026):** a private test design system was published from Claude Code with `foundations/tokens.json` and its README and the 16 files in `assets/` (the local explorations index, `explorations/index.md`). Every file and image was accepted. Images go to the artifact's asset store and are listed by group in its index; PNGs are stored byte for byte, SVGs re-serialized (`<path …></path>` for `<path …/>`, the same drawing). Whether the page shows the extra families, and loads Geist, is checked on the page.
