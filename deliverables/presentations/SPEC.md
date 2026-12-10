<!--
Created: Dec 10, 2026
Created by: Julio Caunedo
Last updated: Dec 10, 2026
Latest update: Five content slides joined the reference set (17 to 21: features and bars, figures and bars, a roadmap, a title with a product screen, a list with a radar chart), designed in Figma from outside references in the brand's colors and components, and rebuilt in the layout components. The shared CSS gained a bar chart card, chart legends and the smaller text styles. Why: the set had no roadmap, no bar or radar chart with a legend, and no slide that shows a product.
Recent updates: Earlier the same day, "Content slide layouts" put the reference set in three layout components (ContentSplit, ContentDark, ContentLight) whose previews rebuild every reference slide as HTML at Figma's positions. Before that, the cover's values all became tokens, every pattern got a link to its Figma source, and "Building slides in Claude Slides" was added, after the cover, the section divider and the first 17 content slides came in from Figma.
Scope: the format rules for Archie Labs presentations, made as Claude Slides decks styled by the Archie Labs Design System: slide size, margins and grid, type hierarchy, the footer, backgrounds, the logo, images, charts, tables and diagrams, and the slide patterns.
Purpose: give people and the create-presentation skill one place for each presentation rule, written in token names, so every deck applies it the same way.
-->

# Presentations

The rules every Archie Labs deck follows. What a presentation must do, and the list of what this specification covers, are in [PRD.md](../../PRD.md), "Presentations". Values are named by their token in [foundations/tokens.json](../../foundations/tokens.json), never written raw ([ARCHITECTURE.md](../../ARCHITECTURE.md), "How the parts work together").

Each rule is designed in Figma first (`archielabs-brand.ds`), then written here. A section that isn't designed yet stays listed under "Still to define" and isn't invented. Each section links to its source in Figma; when the two disagree, Figma wins and this file is updated.

**The Figma pages:**

- [Presentation Covers](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=83-395): the `Cover` component set ("Cover").
- [Section dividers](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=122-92): the `Section divider` component set ("Section divider"). The styles were explored on [Dividers A](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=84-919), [Dividers B](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=84-975), [Dividers C](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=84-651) and [Dividers D](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=84-1001).
- [Content](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=84-1142): the reference content slides, the `List item` and `Pictogram / Person` components ("Lists", "Content slides: the reference set").
- [Footer](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=83-372): the `Footer` component ("Footer").

## Slide size

Every slide is 16:9, on Claude Slides' 1920 × 1080 px canvas ([DESIGN.md](../../DESIGN.md), "One slide size: 16:9").

## Footer

A strip along the bottom of the slide: the logo on the left; the section name, a divider and the page number on the right.

ℹ️ Its source is the [`Footer` component](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=97-1408) on the Footer page of `archielabs-brand.ds`. Every value in it is bound to a variable or style, so the token names below are exact.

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

**Gradient text in Claude Slides:** the section name's gradient is drawn as gradient text, and its box is as wide as its words ([Building slides in Claude Slides](#building-slides-in-claude-slides)).

⚠️ **Risk:** the section name is gradient text, and the logo is PNG only, because SVG has no angular gradient ([PRD.md](../../PRD.md), "Brand inputs needed"). How both come through a `.pptx` export and an import into Google Slides is untested ([ARCHITECTURE.md](../../ARCHITECTURE.md), "Platform check").

## Lists

A bulleted list on a slide: each point is a bullet and its text.

ℹ️ Its source is the [`List item` component](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=115-1226) on the Content page of `archielabs-brand.ds`, first used on the "AI with guardrails" slide.

- **Bullet:** a round dot, `space-1_5` (6 px) across, in the text's color. It sits on the left edge of the text block, flush with the heading above it. Its center is on the middle of the first line's lowercase letters (the x-height), not the middle of the line box: 15.7 px down the 28 px line of `text-xl`, where the line box's middle is 14.
- **Text:** `space-3` (12 px) after the bullet. Text style `text-xl` (Geist, 20 / 28 px, weight 350) on the slides designed so far. A long point wraps under its own text, not under the bullet.
- **Between points:** `list-gap` (8 px).

⚠️ **Gap:** numbered lists, nested lists, and bullets at other text sizes aren't designed yet.

## Cover

The first slide of a deck: the logo, what the deck is, its title, who it's for, the date and the confidentiality notice.

ℹ️ Its source is the [`Cover` component set](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=122-91) on the [Presentation Covers](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=83-395) page of `archielabs-brand.ds`. Its `Style` variant picks one of five backgrounds; its text properties are `Kicker`, `Title`, `Prepared for`, `Date` and `Notice`, so a cover is set without detaching the instance.

**Styles:**

1. **Light:** `gradient-neutral-light`, the logo `archielabs-logo-gradient-black.png`, text in `foreground`.
2. **Dark:** `gradient-neutral-dark-1`.
3. **Spectrum 1:** `gradient-spectrum-to-bottom-right`.
4. **Spectrum 2:** `gradient-denim-amethyst-pomegranate-to-bottom-left`.
5. **Spectrum 3:** the mesh image `archielabs-gradient-mesh-2.png`.

On the four dark styles, the logo is `archielabs-logo-white-red.png` and the text is white.

**Layout,** the same in every style:

- **Logo:** 60 px high (about 529 wide), `space-40` (160 px) from the left edge and `space-36` (144 px) from the top.
- **Content column:** 1600 px wide, from 160 px on the left, between 332 px from the top and `space-24` (96 px) from the bottom.
- **Kicker:** what the deck is ("An introduction to Archie Labs"). `text-6xl` (64 / 64 px, weight 350), at `opacity-60` (60%): `foreground` on Light, `white` on the others.
- **Title:** `space-8` (32 px) below the kicker, at most 1099 px wide, two lines at most. `text-8xl-bold` (104 / 104 px, weight 650): `foreground` on Light, `background` on the others.
- **Prepared for:** "Prepared for {client} by Archie Labs", at the bottom of the column, above the date, 844 px from the top. `text-3xl-medium` (30 / 36 px, weight 450), in the title's color.
- **Date and notice:** one row `space-3` (12 px) below, the date on the left and the notice on the right ("© 2026 Archie Labs · Proprietary and confidential"). `text-2xl` (24 / 32 px, weight 350), in `foreground-muted` on Light, `foreground-subtle` on Dark, `background-defined` on the Spectrum styles.
- **Spectrum bar:** 1600 × 12 px, `radius-4` (16 px), `space-12` (48 px) below the row, 972 px from the top: `gradient-spectrum-to-right`, `gradient-spectrum-to-left` on Spectrum 1, `white` on Spectrum 3.

The cover has no footer.

✅ **Resolved:** every cover value is a token. The title is the type scale's new `8xl` step (`text-8xl-bold`), the kicker's opacity is `opacity-60`, and the two gaps were 13 and 51 px in the first design, snapped to `space-3` and `space-12`; the bar stays where it was.

⚠️ **Gap:** when to use each style isn't defined. Until it is, Light is the default and a deck uses one style.

⚠️ **To confirm:** the notice's wording is as designed. Standard text is Albert Santalo's to approve ([PRD.md](../../PRD.md), "Brand inputs needed").

## Section divider

The slide that opens a section of the deck: its number, title and subtitle, on a dark background.

ℹ️ Its source is the [`Section divider` component set](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=122-235) on the [Section dividers](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=122-92) page of `archielabs-brand.ds`. The four styles were explored on the Dividers [A](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=84-919), [B](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=84-975), [C](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=84-651) and [D](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=84-1001) pages, which stay as they are. The `Style` variant is A, B, C or D; A is the default. The `Section` variant, 01 to 04, sets the section's accent and art; `Title` and `Subtitle` are text properties, and the number is typed over in an instance.

**Section accents,** the same in every style: 01 `cerulean`, 02 `amethyst`, 03 `denim`, 04 `pomegranate`.

⚠️ **Assumption:** a fifth section and later start the cycle again (05 takes 01's accent and art). To confirm.

**Text,** the same in every style:

- **Number:** two digits, at 160 px from the left and 120 px from the top. Geist 176 px, weight 650, outlined, not filled: a 4 px stroke outside the letters in `gradient-spectrum-to-right`.
- **Title:** 1600 px wide, from 160 px on the left. Geist 96 / 104 px, weight 650, `white`.
- **Subtitle:** `space-10` (40 px) below the title. `text-5xl` (48 / 56 px, weight 350), `white`.

**Styles:**

- **A, the default:** `gradient-neutral-horizontal-dark`, the title 728 px from the top. On the right third, from about 1260 px, horizontal lines 4 px thick, 88 to 482 px long, in the four main colors; their arrangement changes with each section, so it's copied from Figma, not drawn anew.
- **B:** `gray-900`, the title 493 px from the top. A panel on the right, 795 px wide from 1125 px, full height: a linear gradient from the accent at the right edge to transparent on the left, at 40% opacity, with a 12 px accent edge on the right.
- **C:** `gradient-neutral-dark-top-bottom`, the title 493 px from the top. One vertical line, 4 px wide and full height, in the accent, 1748 px from the left.
- **D:** a linear gradient from #111B28 at the top to the accent's 950 step at the bottom (`cerulean-950`, `amethyst-950`, `denim-950`, `pomegranate-950`), the title 493 px from the top. The section number again, about 1279 px high, cropped by the slide: placed at 412 px from the left and 110 px above the top, outlined with a 1 px stroke that goes from transparent cerulean to `pomegranate`.

Section dividers have no footer.

⚠️ **Gap:** the number's 176 px and the title's 96 / 104 px aren't on the type scale (it stops at `8xl`, 104 px).

⚠️ **Gap:** some colors aren't bound to tokens: style B's panel on sections 01 and 02 (#0F9EFE and #AD16DB, the old amethyst), style D's start color (#111B28, as in the neutral gradients) and the stops of D's large number.

ℹ️ Claude Slides can't outline text, so the number is placed as an image exported from Figma ([Building slides in Claude Slides](#building-slides-in-claude-slides)). A deck can't type a new number into it: the images cover 01 to 09, and D's large number 01 to 04.

## Content slides: the reference set

Twenty-two designed content slides that show how the brand's colors, type and graphics come together. They're references for new slides, not templates: a new slide takes the composition that fits its content and changes the words, numbers and art to suit.

ℹ️ Their source is the [Content](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=84-1142) page of `archielabs-brand.ds`; each one below links to its frame. The design system holds an image of each in its `SlideReferences` asset group (`assets/SlideReferences/<name>`), named as below, with an image of each cover style and divider style, and rebuilds each one as HTML in its layout component ("Content slide layouts").

**What they share:**

- **Margins:** content starts `space-28` (112 px) from the edges. Panels and color blocks run to the slide's edges.
- **Backgrounds:** white; `gray-100` and `gray-200` for light panels; `denim-100` for a soft panel; `denim-950` as the main dark color, then `amethyst-950`, `gray-900` and `gradient-deep-denim`; `gradient-neutral-dark-1` for a whole dark slide and `gradient-neutral-dark-top-bottom` for a dark panel. A dark panel and a white one side by side, split vertically, is the most common layout.
- **Logo:** on slides with no footer, top left at 112 px, 28 px high: `archielabs-logo-white.png` on dark, `archielabs-logo-gradient-black.png` on light.
- **Eyebrow:** a short uppercase label above the title. Geist 24 / 28 px, weight 450, letter spacing 20%: `gradient-spectrum-to-right` on light slides, as gradient text ([Building slides in Claude Slides](#building-slides-in-claude-slides)); white or `slate-300` on dark.
- **Title:** `text-7xl-bold` (80 / 80 px), or `text-6xl-bold` on a dense slide. A key phrase can take `cerulean` (on dark) or `amethyst-500` (on `amethyst-950`).
- **Big numbers:** the slide's one figure, Geist weight 650 at 120 to 260 px, in `white`, `foreground`, `denim` or `cerulean`.
- **Body text:** `text-xl` and `text-2xl`; list and card titles `text-3xl` and `text-4xl`.
- **Charts:** bars and lines in `denim`, `cerulean`, `amethyst` and `pomegranate`, in that order for a chart's series; bar tracks in `gray-100`; axis lines and labels in `slate-300` to `slate-600`. A chart with more than one series has a legend: a 16 px dot in the series color and its name in `text-lg`. A bar chart can sit in a card (`background-muted`, 24 px corners) with its title and legend; its bars are 64 px wide with 8 px rounded tops, 8 px apart in a group, on a `slate-300` baseline. On a dark slide, a chart's lines are `white` and its areas take the series color at 25%.
- **Footer:** on light slides with a chart or cards ([Footer](#footer)).

**The set,** by what each slide communicates:

1. `content-stat-reasons.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=93-74)): one striking figure and the reasons behind it. A `denim-950` panel with the title and a 260 px figure in `cerulean`; on white, three reasons, each an icon, a title and a line.
2. `content-stat-pair.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=86-1734)): two related figures and one that answers them. On `denim-950`, two figures with a vertical progress bar; on a `denim-100` panel, a third, larger figure in `denim`.
3. `content-stat-mosaic.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=98-864)): a market size, broken into figures. A large figure on white, and a mosaic of color blocks (`amethyst-800`, `cerulean`, `pomegranate`, `denim-950`), each a figure and its label.
4. `content-market-circles.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=98-775)): nested market sizes (total, serviceable, obtainable). On `denim-950`, nested circles in `denim` tints with their figures, and the headline figure in `cerulean`.
5. `content-dot-circle.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=90-60)): a share of a whole, as a field of dots. On `denim-950`, a circle of dots in `denim` and `cerulean` tints, with a pointer to the figure.
6. `content-pictogram-dark.png` and `content-pictogram-light.png` (Figma: [dark](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=98-160), [light](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=97-701)): a ratio of people. A grid of person pictograms (the [`Pictogram / Person`](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=98-161) component), a few in `pomegranate`, with two figures; on `denim-950` or `gray-200`.
7. `content-line-chart.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=98-116)): growth over time. On `denim-950`, a line with marked points, the end figure at the top right, and the source below.
8. `content-growth-curve.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=98-808)): a business model in phases along a curve. On white, a numbered list of phases, and a `denim` curve with labeled points and a figure.
9. `content-bar-comparison.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=86-1538)): two figures compared as bars. A `gray-900` panel with a question; on white, two bars on `gray-100` tracks, each with its figure and a short text. Has the footer.
10. `content-big-word-bars.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=98-895)): one word, one figure and three bars. A 240 px word, a figure and a line on white; three bars in `denim-950`, `pomegranate` and `amethyst`. Has the footer.
11. `content-four-columns.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=93-188)): four points that build to one. A title on white, then four full-height columns (`gray-300`, `gray-100`, `denim-950`, `pomegranate-600`), each a number or figure, a title and a line.
12. `content-four-cards.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=111-1207)): four steps or principles. A header with eyebrow, title and lead, then four numbered cards on `background-muted`, each with a title and bullets (the [list](#lists)). Has the footer.
13. `content-statement-venn.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=93-126)): one statement and the four reasons around it. A `denim-950` panel with the statement and a note; on white, four overlapping `denim-200` circles around a `denim-950` center.
14. `content-numbered-list-panel.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=85-1290)): questions or topics for the audience. A `gradient-deep-denim` panel with an eyebrow and title; on white, four numbered points, each a title and a line.
15. `content-questions-panel.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=101-677)): the same, on `amethyst-950`, the numbers in `amethyst-500`.
16. `content-leader.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=86-1808)): a leader's profile. On white, the eyebrow, a statement and four figures in `denim`; a `gray-900` side panel with the photo, name and role, and the career in three steps (see slide 6 of the first deck built with the system).
17. `content-features-bars.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=139-1298)): three features and the chart they explain. On white, the eyebrow, title and lead, and three features (an icon, a title and a line); a bar chart card on the right, two series. Has the footer.
18. `content-figures-bars.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=139-1369)): two figures and the chart behind them. The same layout, with two 140 px figures in `denim` and `cerulean` and their captions instead of the features; the chart has three series. Has the footer.
19. `content-roadmap.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=140-1316)): a plan over time. On `gradient-neutral-dark-1`, the eyebrow, title and lead; below, four periods split by dashed `slate-700` lines, and workstreams as 56 px pills placed over the periods they span: `gradient-soft-*` with `gray-900` text, or `cerulean` with white text.
20. `content-title-screenshot.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=140-1364)): a product or project and its screen. On white, the eyebrow, a large title and a lead, and a line for the confidentiality notice; on the right, a `gradient-neutral-dark-top-bottom` panel with the screen in a `denim-950` frame (28 px corners, `shadow-2xl`) that runs off the edge.
21. `content-list-radar.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=140-1390)): points and how two options compare. On `amethyst-950`, the title with a key phrase in `amethyst-500`, a lead and four bullets; on the right, a six-axis radar chart, `white` rings and spokes, two series in `cerulean` and `pomegranate`, with its legend.

ℹ️ Slides 17 to 21 were designed from outside references, redrawn in the brand's colors, type and components; their source's brands, text and images aren't kept. In Figma, their charts and icons are the `Chart / Bar`, `Chart / Legend item`, `Roadmap / Bar` and `Icon slot` components, beside `List item` on the Content page.

✅ **Resolved:** the timeline or roadmap pattern has its reference, slide 19.

⚠️ **Gap:** the big numbers (120 to 260 px), the eyebrow's 24 / 28 px and its letter spacing aren't on the type scale or in the tokens.

⚠️ **Gap:** the reference slides hold placeholder and generic text (lorem ipsum, "[Company]"; text from client decks was replaced) and sample figures and chart shapes. They show the composition only: a new slide never reuses their numbers or words as facts.

## Content slide layouts

The reference set comes in three layouts. Each one is a design system component whose preview rebuilds its reference slides as HTML, at Figma's positions, so a new slide starts from working code instead of an image. They're layouts, not templates: a slide takes the reference whose composition fits what it has to say, then changes the words, figures and art.

ℹ️ Their source is the same [Content](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=84-1142) page; each preview tile names the image of the slide it rebuilds.

1. **ContentSplit:** a dark panel, full height, beside a white side. Slides 1, 2, 9, 13, 14, 15, 16 and 20 of the set (the leader's profile and the product screen put their panel on the right).
2. **ContentDark:** a dark background from edge to edge (`denim-950`, or `amethyst-950` and `gradient-neutral-dark-1`), the words on the left or above, the art on the right or below. Slides 4, 5, 6 (dark), 7, 19 and 21.
3. **ContentLight:** white, or `gray-200`, with color blocks, columns and cards, most of them running to the slide's edges. Slides 3, 6 (light), 8, 10, 11, 12, 17 and 18.

**Shared parts,** one CSS for the three layouts:

- **Text:** classes named after the text styles in the tokens (`text-4xl-medium`, `text-7xl-bold`).
- **Big numbers:** `.big` (Geist 650, Figma's automatic line height, 1.3) and `.big-tight` (100%, a figure beside its unit), with the size set on each slide.
- **The eyebrow** and gradient text, **the logo** (28 px high), **the footer** ("Footer"), **the bulleted list** ("Lists").
- **Charts and diagrams:** SVG shapes with HTML labels over them ("Building slides in Claude Slides"). The person pictogram is the `Pictogram / Person` component drawn as an SVG path; a person split into two halves shows a fraction. The bar chart card is HTML (`.bar-card`, `.plot`, `.bar-group`, `.bar`, `.bar-labels`), each bar's height set from its value, and legends are `.legend` and `.legend-item` with a `.swatch`.
- **Placeholders:** bracketed text and figures written as zeros, an icon slot where the reference has an icon (`.icon-slot`, 48 px with `.lg`), "[Photo]" for a person's photo and "[Product screenshot]" for a product's screen.

✅ **Resolved:** content slides reach claude.ai as three layout components with HTML, as well as the images and descriptions above. Before, they were images and descriptions only, and Claude rebuilt each composition by eye.

⚠️ **Risk:** the line chart's spectrum stroke is an SVG `linearGradient`, untested in Claude Slides. If Slides draws it flat, the line takes `denim`.

## Building slides in Claude Slides

How the patterns above are written as a Claude Slides deck, so Slides draws them as designed. Slides reads ordinary HTML and CSS on its 1920 × 1080 canvas, but drops some of it; these are the brand's answers to what it drops.

- **Tokens:** a color is `var(--<token>)`, each one declared in the deck's CSS with its value from the design system's `tokens.json`.
- **Type:** Geist from Google Fonts as a variable font (`family=Geist:wght@100..900`), so the weights 350, 450, 550 and 650 render.
- **Order:** pinned backdrops (images, color panels, lines) come first in the slide, then the text, or the backdrop paints over the text.
- **Gradient backgrounds:** one `linear-gradient` per box, copied from a `gradient-*` token. `gradient-spectrum-logo` is a conic gradient, which Slides can't draw.
- **Mesh backgrounds:** the image `archielabs-gradient-mesh-<n>.png` as an `<img>` pinned at 0, 0, 1920 × 1080, `object-fit: cover`, first in the slide. A CSS `url()` background is dropped.
- **Gradient text** (the eyebrow, the footer's section name): `background: <the gradient>; background-clip: text; -webkit-background-clip: text; -webkit-text-fill-color: transparent`, keeping `color` as the fallback (`brand-prominent`). The text's box must be as wide as its words, `align-self: flex-start` in a flex column or `display: inline-block`: a box that fills the column spreads the gradient past the words, and they show only its first color.
- **Divider number:** the image `divider-number-<NN>.svg` (in the design system's `SlideParts` asset group), 01 to 09, an `<img>` pinned at 164 px from the left and 165 px from the top, at the file's own size (139 px high). Style D's large number is `divider-d-number-<NN>.svg`, 01 to 04, pinned at 472 px from the left and 246 px from the top, 835 px high. Slides has no text outline, and an SVG can't hold live text.
- **Logos:** the PNG files as `<img>`, sized by height with `object-fit: contain`. The files are 3588 × 449 px, narrower than Figma's logo frames: 60 px high is about 480 px wide, 28 px about 224, 24 px about 192.
- **Charts and diagrams:** shapes in an `<svg>`, their labels as text placed over it; an SVG's own text doesn't load fonts.
- **Small text:** the brand's 16 and 20 px sizes (the footer's section name, list text) are below Slides' advice of 24 px at least. They follow the brand.

⚠️ **Gap:** the reference slides' icons aren't exported, and Slides' own icon set isn't the brand's. A slide that needs one leaves the layouts' icon slot. The `Pictogram / Person` component is drawn as an SVG path in the layout components ("Content slide layouts").

## Still to define

From the list in [PRD.md](../../PRD.md), "Presentations", nothing below is designed yet:

- Margins and grid as a rule (the content slides start 112 px from the edges, the cover and dividers 160 px).
- Typography hierarchy as a rule, and content density.
- Background treatments as a rule: when to use which cover style, divider style and dark or light content slide.
- Headers.
- Image placement.
- Chart, table and diagram styling as a rule (the reference set shows charts, no tables).
- Alignment and composition.
- Narrative and presentation structure.
- The slide patterns no reference covers yet: agenda, executive summary, single column, image and text, case study, quote, closing.
