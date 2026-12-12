# Archie Labs Brand & Communications System

An AI-ready brand and communications design system for Archie Labs. It turns its design standards into consistent, editable, branded business deliverables, made on claude.ai: Claude Slides decks, Claude Docs documents, and their PowerPoint, Word and PDF exports.

This repository is **not** a web application, a product UI design system or a component library. Don't bring in web conventions (React, CSS, Tailwind, pixels, breakpoints, components) or conventions from other repositories unless this file or [PRD.md](PRD.md) asks for them.

## Status

Defined, not built. [PRD.md](PRD.md) is written. The brand foundations designed so far are in [foundations/](foundations/) (tokens) and [assets/](assets/) (logos and images), synced from Figma and approved by default. No design system, skills or checks exist yet. Until they do, don't generate a deliverable as if the system were complete: say what's missing ([PRD.md](PRD.md), "Brand inputs needed").

## Project

| Item | Value |
| --- | --- |
| Product | Archie Labs, Archie's professional services arm: custom builds and consulting. Not Archie (the app builder) or Archie Core (its backend-only tier) |
| Core deliverables | Pitch deck, capabilities deck, project specifications, roadmap, client proposal, generated on claude.ai ([PRD.md](PRD.md), "Content types") |
| Formats | Presentations: Claude Slides, 16:9, styled by the Archie Labs Design System. Documents: Claude Docs, brand-light. PDF: exported from either, the main way deliverables are shared |
| Users | Consumers request deliverables. The maintainer keeps the standards ([PRD.md](PRD.md), "Who it serves") |
| Figma | `archielabs-brand.ds` (`fileKey` `QPbgTQK6WYk8UcJccYuYXo`): where the brand is designed. Its `primitives` collection started as a copy of `archielabs.ds` (`w8YHn6HqwgvKEyFOYkDFmW`): of that file's `primitives`, it keeps the spacing, the 14 base radius sizes, the font sizes and paragraph gaps, and only white, black and the gray and slate scales of the colors (`color/gray` names gray's 900 step). The Archie Labs main colors (`color/cerulean`, `denim`, `amethyst`, `pomegranate`, each pointing to its main step of a 50–950 scale) are designed here and shown on the Color page, with the gray and slate scales. `font-family` and `font-weight` come from the source's `semantic` collection (Archie mode). The `shadow/*` variables and effect styles are shadcn's seven shadows (Tailwind v4, `2xs` to `2xl`), and the `line-height/*` values are Tailwind v4's default leading for each font size, in px (`xxs`, which Tailwind doesn't have, is 16, and `5xl` is 56 where Tailwind has 48). Its `semantic` collection drafts the color roles (`colors/tone/*`, `colors/foreground/*`, `colors/background/*` and `colors/card/*`) as aliases of `primitives`. Its gradient paint styles (`gradient/*`, Styles page) take their colors from the color variables, except the six `gradient/neutral/*` grays. Its 60 text styles (12 sizes, each in 5 weights, in Geist) take every spec from the type variables, and its Typography page shows each one with its name, specs and a sample. Its Logos page holds eight components, the seven logo variants and the mark, exported to `assets/` with the mesh gradient images; its Logo Covers page holds 20 frames, the logo centered on each gradient, exported to `assets/logo-covers/`. Its Footer page holds the slide footer component; its Presentation Covers page the `Cover` component set (five styles); its Section dividers page the `Section divider` component set (styles A to D, A the default, × sections 01 to 04, with D's second background in the four main colors), built from the Dividers A to D exploration pages, which stay; and its Content page the 39 reference content slides, the three Thank you slides (Light, Dark, Spectrum 1, as frames), the `List item` component for bullets, and the `Chart / Bar`, `Chart / Legend item`, `Roadmap / Bar`, `Icon slot`, `Arrow / Down`, `Tag`, `Service card`, `Comparison / Header`, `Comparison / Row`, `Takeaway block` and `Point / Title and text` components. All are specified in `deliverables/presentations/SPEC.md`; the divider numbers, the Thank you's icons and images of the designed slides are exported to `assets/slide-parts/` and `assets/slide-references/`. Its variables and styles are synced to `foundations/tokens.json`. What's designed in the file is approved by default |
| Work tracking | ⚠️ Not set ([CONVENTIONS.md](CONVENTIONS.md), "IDs") |

## Where things are

Read these before working on the area they cover. Each one has one job; don't duplicate one file's content in another.

- **[PRD.md](PRD.md):** what the system must do. The authority on behavior, scope and decisions.
- **[ARCHITECTURE.md](ARCHITECTURE.md):** how the repository is organized and how its parts work together. Technical recommendations.
- **[DESIGN.md](DESIGN.md):** the design language, and fragile rules to protect from being "fixed" back.
- **[CONVENTIONS.md](CONVENTIONS.md):** naming, files, units, versions, commits, and how specs are written.
- **[DECISIONS.md](DECISIONS.md):** why significant decisions were made, and the alternatives turned down. Grep it before proposing a change of direction.
- **[CHANGELOG.md](CHANGELOG.md):** what changed in each version.
- **[foundations/](foundations/):** the brand values: `tokens.json`, in the shape the Design System reads, and the README the design system opens with. Synced from Figma ([DESIGN.md](DESIGN.md), "The token file keeps the design system's shape and Figma's aliases").
- **`guidelines/`, `deliverables/<format>/SPEC.md`:** the rules that need judgment, and each format's rules. Only [deliverables/presentations/SPEC.md](deliverables/presentations/SPEC.md) exists so far, with the slide footer.
- **`deliverables/<format>/recipes/`:** one recipe per content type: its purpose, inputs, sections in order and the slides each uses. Only the pitch deck's exists, as a draft ([deliverables/presentations/recipes/pitch-deck.md](deliverables/presentations/recipes/pitch-deck.md)).
- **[assets/](assets/):** the logo and image files, exported from Figma, the Lucide icons the design system carries (`icons/lucide/`, listed in `design-system/icons.json`), with the logo covers (`logo-covers/`), the divider numbers (`slide-parts/`) and images of the designed slides (`slide-references/`).
- **[design-system/](design-system/):** the design system's own files (components, the CSS several previews share in `partials/`, asset group READMEs, `assets.json`, the asset index). With `foundations/`, `assets/` and SPEC.md, the design system's whole source ([ARCHITECTURE.md](ARCHITECTURE.md), "The design system is built from the repository").
- **`documents/`:** project documents for people (the project brief), local only (ignored by Git). **`explorations/index.md`:** the index of explorations, local only (ignored by Git).

## Producing a deliverable

When asked for a presentation, document or PDF, follow the workflow in [PRD.md](PRD.md), "How a deliverable gets made". In short:

1. **Identify the deliverable:** format, content type, purpose and audience. Ask when one can't be told from the request.
2. **Load the specifications:** the foundations, the format's SPEC.md and, when one exists, the content type's recipe. Don't work from memory of an earlier version.
3. **Apply the brand foundations** without being asked. The requester never has to specify fonts, colors, margins or layouts.
4. **Handle missing information:** ask for required inputs, or leave a visible placeholder. Never invent client names, results, metrics, quotes, prices, dates, team members or commitments.
5. **Agree the outline** before generating anything longer than a few slides or pages.
6. **Select slide patterns and sections** by what each piece of content has to communicate.
7. **Generate** the deck as a Claude Slides deck with the Archie Labs Design System, or the document as a Claude Doc.
8. **Validate:** render and look at every page where rendering is available, run the checks, fix what fails.
9. **Hand over** the file, and list placeholders and anything unconfirmed. Never send a deliverable outside Archie Labs.

Never write contract or legal terms: a statement of work uses only approved clauses, word for word, and Albert Santalo approves new ones.

## Rules that always hold

- **Never redefine a brand standard,** and never invent one. A color, typeface, logo or visual rule comes only from the brand's source: what's designed in Figma, synced to `foundations/` and `assets/`, and approved by default. A missing definition is marked to be defined and reported, never filled with a guess.
- **One source of truth.** A value lives in `foundations/`, a rule in one guideline or SPEC.md. Everything else refers to it by name.
- **Names:** Archie, Archie Core and Archie Labs are three different things and are never used interchangeably. Competitors are described accurately and fairly: the critique is about the approach, never the company.
- **No client content in the repository.** Examples and tests use made-up data. Generated deliverables go to `output/`, which Git ignores.
- **Specifications before implementation.** Don't build a design system change, recipe or skill before its specification exists. Don't add a dependency, a directory or infrastructure without a defined responsibility.
- **Deterministic checks first.** Don't leave to AI judgment what a program can check.

## Keeping the docs current

- **A change that settles or changes what the system does** (a format rule, a workflow step, what agents may do, scope, ownership) updates [PRD.md](PRD.md), or the format's SPEC.md for a format rule, in the same change. Mark it `✅ **Resolved:**`, close the open question it answers, and rewrite the header's update lines ([CONVENTIONS.md](CONVENTIONS.md), "Spec writing"). Say which file you updated.
- **A change to a brand standard, the design system, a skill or a check** gets a [CHANGELOG.md](CHANGELOG.md) entry under "Unreleased".
- **A decision someone could reopen** (an alternative turned down, a change of direction, a trade-off) gets an entry in [DECISIONS.md](DECISIONS.md), following its format.
- **A fragile rule** a later edit could undo goes in [DESIGN.md](DESIGN.md), with what it protects.
- **A change to the structure or to how parts connect** updates [ARCHITECTURE.md](ARCHITECTURE.md).
- **Not defined anywhere?** Ask, then record the answer in the file that owns it.

## Commands

Python 3, standard library only.

- `python3 scripts/design_system.py build`: assembles the design system in `output/design-system/project/`, lists the files to publish (`files.json`) and the pictures to upload (`to-upload.json`).
- `python3 scripts/design_system.py record <Group>/<file> <blob-id>`: records a picture's upload in `design-system/assets.json`.
- `python3 scripts/design_system.py index <live design-system.json> --by <name> --note <text>`: writes the artifact's index from the live one, read just before.
- `python3 scripts/agent_check.py prepare --out <folder>` and `grade --out <folder>`: the design system agent check, whether an agent reading only the published design system answers a deck author's questions ([validation/design-system-agent/README.md](validation/design-system-agent/README.md)). The folder is outside the repository. In Claude Code, `/ds-agent-check` runs it after a publish that adds or changes a slide or a SPEC.md rule.

**Publishing the design system** (Claude Code, with the claude.ai artifact tools): build; upload each picture in `to-upload.json` to the design system and record it; build again; `list_files` and read the live `project/design-system.json`; run `index` on it; publish the files in `files.json` and the index last, in one `publish_files` call (mode patch). The packaging script adds its commands here when it lands.
