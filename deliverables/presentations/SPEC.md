<!--
Created: Dec 10, 2026
Created by: Julio Caunedo
Last updated: Dec 10, 2026
Latest update: Created, with the slide footer and bulleted lists, designed in Figma. The footer's section name is `text-base` (16 / 24 px); a list's bullet is a 6 px dot flush with the text block's left edge, and items are `list-gap` (8 px) apart.
Scope: the format rules for Archie Labs presentations, made as Claude Slides decks styled by the Archie Labs Design System: slide size, margins and grid, type hierarchy, the footer, backgrounds, the logo, images, charts, tables and diagrams, and the slide patterns.
Purpose: give people and the create-presentation skill one place for each presentation rule, written in token names, so every deck applies it the same way.
-->

# Presentations

The rules every Archie Labs deck follows. What a presentation must do, and the list of what this specification covers, are in [PRD.md](../../PRD.md), "Presentations". Values are named by their token in [foundations/tokens.json](../../foundations/tokens.json), never written raw ([ARCHITECTURE.md](../../ARCHITECTURE.md), "How the parts work together").

Each rule is designed in Figma first (`archielabs-brand.ds`), then written here. A section that isn't designed yet stays listed under "Still to define" and isn't invented.

## Slide size

Every slide is 16:9, on Claude Slides' 1920 × 1080 px canvas ([DESIGN.md](../../DESIGN.md), "One slide size: 16:9").

## Footer

A strip along the bottom of the slide: the logo on the left; the section name, a divider and the page number on the right.

ℹ️ Its source is the `Footer` component on the Footer page of `archielabs-brand.ds`. Every value in it is bound to a variable or style, so the token names below are exact.

**Position:**

- 1824 × 32 px, across the slide: `space-12` (48 px) from the left and right edges, `space-10` (40 px) from the bottom edge.
- Its two groups sit at either end, vertically centered on each other.

**Left: the logo.**

- The gradient wordmark with the dark badge (`archielabs-logo-gradient-black.png`), 24 px high, its width following its proportions (about 212 px).

**Right: section name, divider, page number.** Aligned to the right margin, `space-6` (24 px) apart, vertically centered.

1. **Section name:** the name of the deck section the slide belongs to. Text style `text-base` (Geist, 16 / 24 px, weight 350), filled with the `gradient-denim-amethyst-pomegranate-to-bottom-left` gradient.
2. **Divider:** a vertical line, 1 px wide and about 23 px high, in `background-defined`.
3. **Page number:** the slide's number in the deck. Text style `text-2xl` (Geist, 24 / 32 px, weight 350), in `slate-300`.

In Figma, the section name and the page number are the component's text properties, `Section name` and `Page number`, so a slide sets them without detaching the instance.

⚠️ **Assumption:** the page number has two digits, with a leading zero (`01`, `02`… `10`), read from the component's placeholder, `00`. To confirm.

⚠️ **Gap:** which slides show the footer isn't defined: whether the cover, the section dividers and the closing slide have it.

⚠️ **Gap:** the footer is designed for light backgrounds only (a dark logo, a light gray divider). A dark slide has no footer variant yet.

⚠️ **Risk:** the section name is gradient text, and the logo is PNG only, because SVG has no angular gradient ([PRD.md](../../PRD.md), "Brand inputs needed"). How both come through a `.pptx` export and an import into Google Slides is untested ([ARCHITECTURE.md](../../ARCHITECTURE.md), "Platform check").

## Lists

A bulleted list on a slide: each point is a bullet and its text.

ℹ️ Its source is the `List item` component on the Content page of `archielabs-brand.ds`, first used on the "AI with guardrails" slide.

- **Bullet:** a round dot, `space-1_5` (6 px) across, in the text's color. It sits on the left edge of the text block, flush with the heading above it. Its center is on the middle of the first line's lowercase letters (the x-height), not the middle of the line box: 15.7 px down the 28 px line of `text-xl`, where the line box's middle is 14.
- **Text:** `space-3` (12 px) after the bullet. Text style `text-xl` (Geist, 20 / 28 px, weight 350) on the slides designed so far. A long point wraps under its own text, not under the bullet.
- **Between points:** `list-gap` (8 px).

⚠️ **Gap:** numbered lists, nested lists, and bullets at other text sizes aren't designed yet.

## Still to define

From the list in [PRD.md](../../PRD.md), "Presentations", nothing below is designed yet:

- Margins and grid for the content area (the footer's margins are above).
- Typography hierarchy, titles and subtitles, content density.
- Background treatments.
- The logo's position outside the footer.
- Headers.
- Image placement.
- Chart, table and diagram styling.
- Alignment and composition.
- Narrative and presentation structure.
- The slide patterns: cover, agenda, executive summary, section divider, single column, two columns, image and text, comparison, key metrics, chart or table, process or workflow, timeline or roadmap, case study, quote, closing.
