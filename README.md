# Archie Labs Brand & Communications System

The source of truth for how Archie Labs looks, sounds and structures its work, written so that people and AI agents can both use it to produce consistent, branded deliverables on claude.ai: decks, documents and their PDF exports.

It's not a web application or a UI component library, and it's more than a set of templates. The goal is to make design standards executable by AI: anyone at Archie Labs asks for a deliverable in plain words, and gets one that follows the standards automatically.

## Status

**Defined, not built.** The specification is in [PRD.md](PRD.md). The brand foundations are coming in from Figma ([foundations/](foundations/), [assets/](assets/)); next come the presentation and document modules ([PRD.md](PRD.md), "Roadmap"). Until the MVP ships, there's nothing to install or run.

## What it produces

- **Presentations:** Claude Slides decks, 16:9, styled by the Archie Labs Design System. They export to PowerPoint and PDF.
- **Documents:** Claude Docs, with the Archie Labs structure and voice but few brand styles, since Docs can't take a design system yet. They export to Word and PDF.
- **PDF:** exported from either, the main way deliverables are shared.

All of them are editable on claude.ai, and their exports open in Google Slides and Google Docs too. The system is built first for five client deliverables: pitch decks, capabilities decks, project specifications, roadmaps and client proposals ([PRD.md](PRD.md), "Content types").

## Using it

**To request a deliverable (consumers):** you'll ask Claude on claude.ai, in the Archie team workspace, in plain words. For example: "Create a professional client proposal from these meeting notes using the Archie Labs document standards." You supply the content, the goal and the audience, review the result, and send it yourself. ⚠️ Not available yet: the channels and onboarding steps come with the MVP.

**To see the brand:** the Archie Labs Design System on claude.ai shows the colors, typefaces, logos, assets and examples. ⚠️ Not available yet: it's published once the platform check settles how ([ARCHITECTURE.md](ARCHITECTURE.md), "Platform check").

**To maintain the system:** clone this repository and open it in Claude Code. [CLAUDE.md](CLAUDE.md) tells Claude how to work here. Changes to brand standards go through a pull request ([CONVENTIONS.md](CONVENTIONS.md), "Maintenance").

## Generation workflows

Three skills are planned for the MVP:

- **create-presentation:** a branded Claude Slides deck from your content, objective and audience.
- **create-document:** a Claude Doc with the right structure, voice and content.
- **brand-review:** checks any deliverable against the Archie Labs standards and says what to fix.

Each one asks for missing information instead of inventing it, agrees the outline with you before building anything long, and checks its own output ([PRD.md](PRD.md), "How a deliverable gets made").

## How the repository is organized

| File or folder | What it's for |
| --- | --- |
| [PRD.md](PRD.md) | What the system must do. The authority |
| [ARCHITECTURE.md](ARCHITECTURE.md) | How the repository is organized and how its parts work together |
| [DESIGN.md](DESIGN.md) | The design language, and the rules to protect |
| [CONVENTIONS.md](CONVENTIONS.md) | Naming, units, files, versions and spec writing |
| [DECISIONS.md](DECISIONS.md) | Why significant decisions were made |
| [CHANGELOG.md](CHANGELOG.md) | What changed in each version |
| [CLAUDE.md](CLAUDE.md) | How Claude works in this repository |
| [documents/](documents/) | Project documents for people, such as the [project brief](documents/project-brief.md) |
| [explorations/](explorations/) | The index of explorations published as claude.ai artifacts |
| [foundations/](foundations/) | The brand values as tokens, in the design system's format. Synced from Figma |
| [assets/](assets/) | The logo and image files |

The folders for guidelines, formats, skills and checks are created as their content arrives ([ARCHITECTURE.md](ARCHITECTURE.md), "Structure").
