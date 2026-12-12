<!--
Created: Dec 10, 2026
Created by: Julio Caunedo
Last updated: Dec 12, 2026
Latest update: section divider style D has a second background: any main color, from its 950 step at the top to its 800 step, whatever the section's number ("Section divider"). It gives a deck dividers in the brand's colors beside the dark ones.
Recent updates: Earlier on Dec 12, the design system took 60 of Lucide's icons as its `Icons` component, copied into a slide with the token's hex as the stroke; the brand's icons became Lucide's; slide 19's period lines became separate elements; and slides 36 and 37 joined the set.
Scope: the format rules for Archie Labs presentations, made as Claude Slides decks styled by the Archie Labs Design System: slide size, margins and grid, type hierarchy, the footer, backgrounds, the logo, images, charts, tables and diagrams, and the slide patterns.
Purpose: give people and the create-presentation skill one place for each presentation rule, written in token names, so every deck applies it the same way.
-->

# Presentations

The rules every Archie Labs deck follows. What a presentation must do, and the list of what this specification covers, are in [PRD.md](../../PRD.md), "Presentations". Values are named by their token in [foundations/tokens.json](../../foundations/tokens.json), never written raw ([ARCHITECTURE.md](../../ARCHITECTURE.md), "How the parts work together").

Each rule is designed in Figma first (`archielabs-brand.ds`), then written here. A section that isn't designed yet stays listed under "Still to define" and isn't invented. Each section links to its source in Figma; when the two disagree, Figma wins and this file is updated.

**The Figma pages:**

- [Presentation Covers](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=83-395): the `Cover` component set ("Cover").
- [Section dividers](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=122-92): the `Section divider` component set ("Section divider"). The styles were explored on [Dividers A](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=84-919), [Dividers B](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=84-975), [Dividers C](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=84-651) and [Dividers D](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=84-1001).
- [Content](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=84-1142): the reference content slides, the `List item` and `Pictogram / Person` components ("Lists", "Content slides: the reference set"), and the three Thank you slides ("Thank you").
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

- The gradient wordmark with the dark badge (`archielabs-logo-gradient-black.png`), a 24 px frame in Figma, its width following its proportions (about 212 px). The PNG, which holds the badge above the frame, is placed 26.9 px high and 2.9 px higher, so the frame stays centered in the strip ([Building slides in Claude Slides](#building-slides-in-claude-slides)).

**Right: section name, divider, page number.** Aligned to the right margin, `space-6` (24 px) apart, vertically centered.

1. **Section name:** the name of the deck section the slide belongs to. Text style `text-base` (Geist, 16 / 24 px, weight 350), filled with the `gradient-denim-amethyst-pomegranate-to-bottom-left` gradient.
2. **Divider:** a vertical line, 1 px wide and about 23 px high, in `background-defined`.
3. **Page number:** the slide's number in the deck. Text style `text-2xl` (Geist, 24 / 32 px, weight 350), in `slate-300`.

In Figma, the section name and the page number are the component's text properties, `Section name` and `Page number`, so a slide sets them without detaching the instance.

⚠️ **Assumption:** the page number has two digits, with a leading zero (`01`, `02`… `10`), read from the component's placeholder, `00`. To confirm.

✅ **Resolved:** the cover, the section dividers and the Thank you slide have no footer. Content slides have it on light slides with a chart or cards ("Content slides: the reference set").

**One logo a slide:** a slide with the footer has no other logo. The footer's logo is its only one: never the corner logo too, top left or anywhere else. The corner logo is for content slides without the footer.

✅ **Resolved:** the logo is never repeated on a slide. A deck built with the system put the corner logo above the title and the footer below it on the same slide, which read as the logo twice.

⚠️ **Gap:** the footer is designed for light backgrounds only (a dark logo, a light gray divider). A dark slide has no footer variant yet.

**Gradient text in Claude Slides:** the section name's gradient is drawn as gradient text, and its box is as wide as its words ([Building slides in Claude Slides](#building-slides-in-claude-slides)).

⚠️ **Risk:** the section name is gradient text, and the logo is PNG only, because SVG has no angular gradient ([PRD.md](../../PRD.md), "Brand inputs needed"). How both come through a `.pptx` export and an import into Google Slides is untested ([ARCHITECTURE.md](../../ARCHITECTURE.md), "Platform check").

## Lists

A bulleted list on a slide: each point is a bullet and its text.

ℹ️ Its source is the [`List item` component](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=115-1226) on the Content page of `archielabs-brand.ds`, first used on the "AI with guardrails" slide.

- **Bullet:** a round dot, `space-1_5` (6 px) across, in the text's color. It sits on the left edge of the text block, flush with the heading above it. Its center is on the middle of the first line's lowercase letters (the x-height), not the middle of the line box: 15.7 px down the 28 px line of `text-xl`, where the line box's middle is 14.
- **Text:** `space-3` (12 px) after the bullet. Text style `text-xl` (Geist, 20 / 28 px, weight 350) on the slides designed so far. A long point wraps under its own text, not under the bullet.
- **Between points:** `list-gap` (8 px).
- **In a Claude Slides deck:** each point is a row of two blocks, the dot and the text: `<div class="li"><div class="li-dot"></div><p>Point</p></div>`. The dot is never a `<span>` inside the text, because Slides keeps only color, bold, italic and underline on a phrase inside a line, so a sized, painted span is dropped and the point loses its bullet ([Building slides in Claude Slides](#building-slides-in-claude-slides)).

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

- **Logo:** a 60 px frame in Figma (about 529 wide), `space-40` (160 px) from the left edge and `space-36` (144 px) from the top. The PNG, which holds the badge above the frame, is placed 67.3 px high and 7.3 px higher ([Building slides in Claude Slides](#building-slides-in-claude-slides)).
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

ℹ️ Its source is the [`Section divider` component set](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=122-235) on the [Section dividers](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=122-92) page of `archielabs-brand.ds`. The four styles were explored on the Dividers [A](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=84-919), [B](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=84-975), [C](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=84-651) and [D](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=84-1001) pages, which stay as they are. The `Style` variant is A, B, C or D; A is the default. The `Section` variant, 01 to 04, sets the section's accent and art; the `Background` variant is `Accent` on every style, and on D can also be `Cerulean`, `Amethyst`, `Denim` or `Pomegranate` (D's second background, below); `Title` and `Subtitle` are text properties, and the number is typed over in an instance.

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
  - **D's second background:** in place of the accent gradient, one main color from its 950 step at the top to its 800 step at the bottom (`cerulean-950` to `cerulean-800`, and the same for `amethyst`, `denim` and `pomegranate`). Any of the four, whatever the section's number; the numbers, the large number and the text don't change.

    ✅ **Resolved:** style D has a second background, a main color's 950 to 800 steps, chosen freely, not tied to the section's accent. Tried in a deck, then added to the `Section divider` set as the `Background` variant.

Section dividers have no footer.

⚠️ **Gap:** the number's 176 px and the title's 96 / 104 px aren't on the type scale (it stops at `8xl`, 104 px).

⚠️ **Gap:** some colors aren't bound to tokens: style B's panel on sections 01 and 02 (#0F9EFE and #AD16DB, the old amethyst), style D's start color (#111B28, as in the neutral gradients) and the stops of D's large number.

ℹ️ Claude Slides can't outline text, so the number is placed as an image exported from Figma ([Building slides in Claude Slides](#building-slides-in-claude-slides)). A deck can't type a new number into it: the images cover 01 to 09, and D's large number 01 to 04.

## Thank you

The last slide of a deck: the logo, "Thank you", the presenter's name and contact, and the website, all centered on the slide.

ℹ️ Its source is three frames named "Thank you" on the [Content](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=84-1142) page of `archielabs-brand.ds`: [Spectrum 1](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=147-2191), [Dark](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=147-2262) and [Light](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=147-2291). They're frames, not a component set like the cover's, so their text isn't set through properties.

**Styles,** the cover's backgrounds of the same names ("Cover"):

1. **Light:** `gradient-neutral-light`, the logo `archielabs-logo-gradient-black.png`, text in `foreground`, the website in `denim`.
2. **Dark:** `gradient-neutral-dark-1`.
3. **Spectrum 1:** `gradient-spectrum-to-bottom-right`.

On Dark and Spectrum 1, the logo is the all-white `archielabs-logo-white.png` (not the cover's white and red), with a long shadow toward the bottom left, and all the text is `white`.

⚠️ **Assumption:** a deck's Thank you takes its cover's style: Light after Light, Dark after Dark, Spectrum 1 after any Spectrum cover (there's no Spectrum 2 or 3 Thank you). Light is the default, as for the cover. To confirm.

**Layout,** the same in every style, each line centered on the slide:

- **Logo:** 72 px high (about 576 wide), its top 225 px from the top, its left edge at 677 px. In Figma its frame is 64 px high at 233 px, and the "Labs" badge overflows it by 8 px at the top; the PNG holds the badge, so it's placed taller and higher ([Building slides in Claude Slides](#building-slides-in-claude-slides)).
- **Shadow** (Dark and Spectrum 1): five black drop shadows offset down and to the left, from (−12.8, 10.7) px, blur 36.4, at 40% to (−317.4, 268.2) px, blur 116.2, at 1%. As written in the `SlideThankYou` component's CSS.
- **Title:** "Thank you", one line, its 104 px line box 488 px from the top (centered on the slide's middle). Geist 168 px, weight 550 (`weight-semibold`), line height `leading-8xl` (104 px): the letters overflow the line box, as designed.
- **Name:** the presenter's name, 740 px from the top. `text-5xl` (48 / 56 px, weight 350).
- **Contact:** 21 px below the name (817 px from the top), a row of two items `space-6` (24 px) apart: a 24 px icon, 9 px, then the email; the same with the phone. Geist 24 px, weight 450 (`text-2xl-medium`'s size and weight), on a 24 px line. The icons are Lucide's `mail` and `smartphone`, at 60% opacity: `icon-mail-<color>.svg` and `icon-smartphone-<color>.svg` in the design system's `SlideParts` group, `foreground` on Light, `white` on the others.
- **Website:** "archielabs.com", 950 px from the top. `text-2xl` (24 / 32 px, weight 350).

The Thank you has no footer.

⚠️ **To confirm:** Figma shows Albert Santalo's name, email and phone. Whether they're the default when the requester names no presenter isn't decided; until it is, the name and contact are asked for or left as placeholders, never filled in by guess.

⚠️ **Gap:** the title's 168 px, the 21 px and 9 px gaps, and the logo's shadow aren't tokens.

⚠️ **Risk:** whether Claude Slides draws a CSS `filter` is untested. If it drops it, the logo shows without its shadow.

## Content slides: the reference set

Thirty-three designed content slides that show how the brand's colors, type and graphics come together. They're references for new slides, not templates: a new slide takes the composition that fits its content and changes the words, numbers and art to suit.

ℹ️ Their source is the [Content](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=84-1142) page of `archielabs-brand.ds`; each one below links to its frame. The design system holds an image of each in its `SlideReferences` asset group (`assets/SlideReferences/<name>`), named as below, with an image of each cover style, divider style and Thank you style, and rebuilds each one as HTML in its layout component ("Content slide layouts").

**What they share:**

- **Margins:** content starts `space-28` (112 px) from the edges. Panels and color blocks run to the slide's edges.
- **Backgrounds:** white; `gray-50`, `gray-100` and `gray-200` for light panels; `denim-100` for a soft panel; `denim-950` as the main dark color, then `amethyst-950`, `gray-900`, `gray-800` and `gradient-deep-denim`; `gradient-neutral-dark-1` for a whole dark slide and `gradient-neutral-dark-top-bottom` for a dark panel. A dark panel and a white one side by side, split vertically, is the most common layout.
- **Logo:** on slides with no footer, top left at 112 px, a 28 px frame in Figma (the PNG 31.4 px high, 3.4 px higher): `archielabs-logo-white.png` on dark, `archielabs-logo-gradient-black.png` on light.
- **Eyebrow:** a short uppercase label above the title. Geist 24 / 28 px, weight 450, letter spacing 20%: `gradient-spectrum-to-right` on light slides, as gradient text ([Building slides in Claude Slides](#building-slides-in-claude-slides)); white or `slate-300` on dark.
- **Title:** `text-7xl-bold` (80 / 80 px), or `text-6xl-bold` on a dense slide. A key phrase can take `cerulean` (on dark) or `amethyst-500` (on `amethyst-950`).
- **Big numbers:** the slide's one figure, Geist weight 650 at 120 to 260 px, in `white`, `foreground`, `denim` or `cerulean`.
- **Body text:** `text-xl` and `text-2xl`; list and card titles `text-3xl` and `text-4xl`.
- **Charts:** bars and lines in `denim`, `cerulean`, `amethyst` and `pomegranate`, in that order for a chart's series; bar tracks in `gray-100`; axis lines and labels in `slate-300` to `slate-600`. A chart with more than one series has a legend: a 16 px dot in the series color and its name in `text-lg`. A bar chart can sit in a card (`background-muted`, 24 px corners) with its title and legend; its bars are 64 px wide with 8 px rounded tops, 8 px apart in a group, on a `slate-300` baseline. On a dark slide, a chart's lines are `white` and its areas take the series color at 25% (20% for `amethyst-600`); a radar's rings and spokes are `gray-600` on `gray-800`.
- **Tables:** every value in a table is in `foreground`, never `foreground-muted` or `foreground-subtle`, whatever the column; weight, not a lighter gray, sets a value apart. Only the column headings can be muted.

  ✅ **Resolved:** table values are always `foreground`. A comparison table had its values for the options not recommended in `foreground-muted`, which read as disabled, not as data.
- **Footer:** on light slides with a chart or cards ([Footer](#footer)).

**The set,** by what each slide communicates:

1. `content-stat-reasons.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=93-74)): one striking figure and the reasons behind it. A `denim-950` panel with the title and a 260 px figure in `cerulean`; on white, three reasons, each an icon, a title and a line.
2. `content-stat-pair.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=86-1734)): two related figures and one that answers them. On `denim-950`, two figures with a vertical progress bar; on a `denim-100` panel, a third, larger figure in `denim`.
3. `content-stat-mosaic.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=98-864)): a market size, broken into figures. A large figure on white, and a mosaic of color blocks (`amethyst-800`, `cerulean`, `pomegranate`, `denim-950`), each a figure and its label.
4. `content-market-circles.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=98-775)): nested market sizes (total, serviceable, obtainable). On `denim-950`, nested circles in `denim` tints with their figures, and the headline figure in `cerulean`.
5. `content-dot-circle.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=90-60)): a share of a whole, as a field of dots. On `denim-950`, the eyebrow in white after a 64 px rule, 4 px thick, in `gradient-spectrum-to-right`, 32 px before it; a circle of dots in `denim` and `cerulean` tints, with a pointer to the figure.
6. `content-pictogram-dark.png` and `content-pictogram-light.png` (Figma: [dark](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=98-160), [light](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=97-701)): a ratio of people. A grid of person pictograms (the [`Pictogram / Person`](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=98-161) component), a few in `pomegranate`, with two figures; on `denim-950` or `gray-200`.
7. `content-line-chart.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=98-116)): growth over time. On a `denim-950` to `denim-900` gradient (top to bottom), the eyebrow in white (no rule), the title in a 1121 px column (four lines at most) and who said it; a line in `gradient-spectrum-to-right`, 5 px, with a 20 px `cerulean` track at 11% behind its last stretch; the points as white rings (3 px) whose centers show the background, the start point in `cerulean` with a white ring in a faint halo; the end figure at the top right, the source below, and the axis in `gray-200` (the months `text-xs-bold`, centered on their ticks; the years at half opacity). On color, `content-line-chart-amethyst.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=164-1651)): the same on an `accent-strong` to `#1850BD` gradient (left to right), with a white line and the last point and the start filled white.

   ⚠️ `#1850BD`, the on-color version's right-hand color, isn't a token: Figma draws it unbound. To define: a token for it, or one of the `denim` steps.
8. `content-growth-curve.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=98-808)): a business model in phases along a curve. On white, a numbered list of phases, and a `denim` curve with labeled points (white rings with a 5 px `denim` outline) and a figure.
9. `content-bar-comparison.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=86-1538)): two figures compared as bars. A `denim-950` panel with a question; on white, two bars on `gray-100` tracks, each with its figure and a short text. Has the footer.
10. `content-big-word-bars.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=98-895)): one word, one figure and three bars. A 240 px word, a figure and a line on white; three bars in `denim-950`, `pomegranate` and `amethyst`. Has the footer.
11. `content-four-columns.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=93-188)): four points that build to one. A title on white, then four full-height columns (`gray-300`, `gray-100`, `denim-950`, `pomegranate-600`), each a number or figure, a title and a line.
12. `content-four-cards.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=111-1207)): four steps or principles. A header with eyebrow, title and lead, then four numbered cards, 406 × 574 px, `space-6` (24 px) apart from 364 px down: the first on `background-muted`, the others on `gray-50`, each with an 8 px `denim` top border and `space-8` (32 px) padding below it. In each, the number (`text-6xl-semibold`) and a small eyebrow in `denim`, a title (`text-4xl-semibold`) and bullets (the [list](#lists)). Has the footer.
13. `content-statement-venn.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=93-126)): one statement and the four reasons around it. A `denim-950` panel with the statement and a note; on white, four overlapping `denim-200` circles around a `denim-950` center.
14. `content-numbered-list-panel.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=85-1290)): questions or topics for the audience. A `gradient-deep-denim` panel with an eyebrow and title; on white, four numbered points, each a title and a line.
15. `content-questions-panel.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=101-677)): the same, on `amethyst-950`, the numbers in `amethyst-500`.
16. `content-leader.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=86-1808)): a leader's profile. On white, the eyebrow, a statement and four figures in `denim`; a light `gray-50` side panel with the photo on white, the name in `foreground`, the role in `foreground-muted`, and the career in three steps split by `gray-300` lines (see slide 6 of the first deck built with the system).
17. `content-features-bars.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=139-1298)): three features and the chart they explain. On white, the eyebrow, title and lead, and three features (an icon, a title and a line); a bar chart card on the right, two series. Has the footer.
18. `content-figures-bars.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=139-1369)): two figures and the chart behind them. The same layout, with two 140 px figures in `denim` and `cerulean` and their captions instead of the features; the chart has three series. Has the footer.
19. `content-roadmap.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=140-1316)): a plan over time. On `gradient-neutral-dark-1`, the eyebrow in white after a 64 px rule, 4 px thick, in `gradient-spectrum-to-right`, then the title and lead; below, four periods split by dashed lines (`white` at 30%, 1 px, 6 px dashes 8 px apart), each line its own element (a 1 px dashed box, or an `x-connector` in a deck) so a person can select, move or delete it, never one drawing over the whole slide, and workstreams as 56 px pills placed over the periods they span: `gradient-soft-*` with `gray-900` text, or `cerulean` with white text.

   ⚠️ In Figma, the lines' white is #FFFFFF unbound, the value of `white`, which the design system uses, and the last line, closing the fourth period, is 2 px where the others are 1. To do: bind the lines to `white` in Figma, and confirm the last line's width.
20. `content-title-screenshot.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=140-1364)): a product or project and its screen. On white, the eyebrow, a large title and a lead, and a line for the confidentiality notice; on the right, a `gradient-neutral-dark-top-bottom` panel with the screen in a frame of `white` at 30% (28 px corners, `shadow-2xl`) that runs off the edge.

   ⚠️ In Figma, the frame's white is #FFFFFF unbound, the value of `white`. To do: bind it to `white` in Figma.
21. `content-list-radar.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=140-1390)): points and how two options compare. On `gray-800`: the white corner logo; the eyebrow in white after a 64 px rule, 2 px thick, in `gradient-spectrum-to-right`; the title in white with a key phrase in `gray-400`, a lead in `slate-300` and four bullets with white dots (the [list](#lists)). On the right, a six-axis radar chart: `gray-600` rings and spokes, two series with 3 px outlines, `cerulean` (its area at 25%) and `amethyst-500` (its area `amethyst-600` at 20%), and the axis labels in `gray-50`; below, the legend, its names in white `text-lg-semibold`.

   ⚠️ In Figma, the second series' area is #AD16DB unbound: the value of `amethyst-600`, which the design system uses. To do: bind it to `amethyst-600` in Figma.
22. `content-agenda.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=161-1425)): what's in the deck. On white, the eyebrow and title; from 288 px, four sections in rows 1696 px wide split by `gray-200` lines (1 px, 32 px above and below the content): an 88 px wide number (`text-6xl-bold`) in gradient text, `gradient-spectrum-to-right`'s colors and stops drawn over the box's first 49 px, so a number runs from `cerulean` to `pomegranate` and its second digit is `pomegranate`; then, 64 px on, the section's title (`text-4xl-semibold`) and one line on what it covers (`text-xl`, `foreground-muted`). Has the footer.
23. `content-about.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=161-1470)): who we are. On white, the eyebrow and a title in two lines at most on the left (720 px); from 960 px, a statement in four lines at most (`text-4xl`, `foreground-muted`), one line that sums it up (`text-4xl`), and the key facts as label and value rows split by `gray-200` lines (`text-lg-semibold` labels 200 px wide, `text-lg` values in `foreground`, as in [Tables](#content-slides-the-reference-set)). Has the footer.
24. `content-four-questions.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=161-1510)): four questions to consider. On white, the eyebrow and title; from 400 px down, four 406 px columns 24 px apart, each a 240 px `denim-50` circle holding a 96 px icon slot and, 40 px below, the question centered (`text-3xl-medium`, three lines at most). Has the footer.
25. `content-three-needs.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=161-1551)): three needs and why they matter. On white, the eyebrow and title; from 360 px down, three 544 px columns 32 px apart, each a `denim` card ("To" in `denim-100`, `text-xl-medium`, then the goal in white, `text-4xl-bold`), a 40 px `foreground` circle with a white down arrow (the `Arrow / Down` component, Lucide's `arrow-down`), and a 320 px `gray-50` card with one or two sentences (`text-3xl`) whose key words are in `denim`. Has the footer.
26. `content-single-column.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=166-1506)): one column of text. On white, the eyebrow and a one-line title; from 360 px down, a 1121 px column: two or three sentences (`text-3xl`), then four bullets (`List item`) 24 px apart. Has the footer.
27. `content-quote.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=166-1549)): a quote. On `denim-950`, the white corner logo; from 372 px down, a 1400 px column: a 200 px opening quote mark in `cerulean` (Geist Bold, 112 px line), the quote in white (`text-6xl-medium`, four lines at most), and, 32 px further down, who said it: a 60 px `slate-50` circle with the person icon, the name (`text-2xl-medium`) and role and company (`text-xl`, `slate-300`).
28. `content-quote-spectrum.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=169-1551)): the same on `gradient-spectrum-to-bottom-right`, the mark and the role in white.
29. `content-quote-amethyst.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=169-1578)): the same on `amethyst-950`, the mark in `amethyst-500`.
30. `content-quote-light.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=169-1605)): the same on white, without the corner logo: the mark in the eyebrow's gradient, the quote and name in `foreground`, the role in `foreground-muted`, the column from 324 px down. Has the footer.
31. `content-history.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=180-1598)): our history, the industries we serve and what we do. On white, the eyebrow and a title in three lines at most on the left (720 px); below, from 452 px, three milestones split by `gray-200` lines (1 px, 32 px above and below the content): the year in `denim` (`text-2xl-bold`, 96 px wide), then, 24 px on, the milestone (`text-2xl-bold`) and one or two lines on it (`text-xl`, `foreground-defined`). From 960 px, "Industries" (`text-2xl-bold`) over a wrapping row of tags 10 px apart (the [`Tag`](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=180-1622) component: `text-xl` in white on `gray-600`, 6 / 20 px padding, fully rounded); from 440 px, "What we do" (`text-2xl-bold`) with one line under it (`text-xl`, `foreground-defined`), then the services stacked 16 px apart (the [`Service card`](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=180-1624) component: `gray-50`, a 5 px `denim` edge on the left, 20 / 24 px padding, `text-xl-semibold`). Has the footer.
32. `content-figures-columns.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=184-1634)): key figures, then the areas behind them. A layout any deck can use. On white, the eyebrow and a one-line title (`text-7xl-bold`) from 104 px down; from 278 px, four figures in 380 px columns 48 px apart, each a 48 px icon in `denim` and, 32 px below, the figure (Geist 650, 80 px on a 64 px line, letter spacing −1 px) and its caption (`text-3xl-bold`), 8 px apart, both in `denim`; from 528 px, three `gray-100` cards 24 px apart, as tall as the tallest, with `radius-6` (24 px) corners and 32 px padding (40 px at the bottom): the area's name (`text-4xl-bold`, `gray-900`), centered, and, 32 px below, three bullets (the [list](#lists) at `text-2xl`, its dot 15 px down, in `foreground-strong`). The source sits at 916 px (`text-base`, `foreground-muted`). Has the footer.

   ⚠️ In Figma, the captions are #1866F7 unbound, the value of `denim`, which the design system uses; the icons are Lucide's `earth`, `square-user-round`, `book-open-text` and `circle-dollar-sign`, which the design system leaves as icon slots until the brand's icons are exported. The cards' 24 px corners are a raw value, the value of `radius-6`. To do: bind the captions to `denim` and the corners to `radius-6` in Figma.
33. `content-four-columns-cards.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=186-2406)): four points that build to one, as cards. Slide 11's content and type in four cards with `radius-8` (32 px) corners, from 339 px down, inside the 112 px margins and 24 px apart (406 × 629 px), below a title at 192 px, with 40 px padding (88 px at the bottom): three in `cerulean-100` with `foreground` text, the third, with the figure, in `pomegranate` with `white` text, its line in `text-3xl-medium`. Each card's number, or its label and 128 px figure, sits at the top, its title (`text-4xl-semibold`) and line (`text-xl`), 32 px apart, from 351 px down in the card.

   ✅ **Resolved:** the cards' corners are 32 px, `radius-8`, no longer 56 px, which no radius token had.

   ⚠️ In Figma, the 32 px corners are a raw value, the value of `radius-8`. To do: bind them.
34. `content-comparison-table.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=208-1719)): options compared, and what it means. On white, the eyebrow and a one-line title (`text-7xl-bold`) from 96 px down, 24 px apart; from 296 px, a table 1696 px wide: a heading row on `gray-50`, the headings in `text-2xl` at weight 550 in `foreground-muted`, the recommended option's heading in the eyebrow's gradient; then four rows split by 1 px `gray-200` lines, each cell 20 px above and below and 24 px to the right, `text-2xl` in `foreground` (the [Tables](#content-slides-the-reference-set) rule), the criterion and the recommended option's value at weight 550, the rest at 350. The first column is 436 px wide with 16 px on its left, the other three 420 px. From 736 px, two takeaways side by side, 32 px apart, each 172 px tall with 32 / 40 px padding and 16 px corners: on `denim-700`, a small eyebrow in `denim-100` and the point in white `text-3xl-bold`; on `gray-700`, a small eyebrow and an example in white `text-3xl`. Has the footer.

   ⚠️ In Figma, the first column's 16 px left padding and the takeaways' 16 px corners are raw values (those of `space-4` and `radius-4`), and the recommended heading's gradient is painted, not the `gradient-spectrum-to-right` style. To do: bind them in Figma.
35. `content-two-screenshots.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=209-1768)): before and after, in two screens and three points. On white, the corner logo at 112, 88 px, and, from 163 px down, the eyebrow and a one-line title, 12 px apart; from 325 px, two screens side by side in `gray-100` frames, the first 708 × 460 px and the second 872 × 459 px, a 111 px right arrow in `foreground` (Lucide's `arrow-right`, the `icon-arrow-right-foreground.svg` slide part) between them; under each, from 797 px, a caption centered in `text-xl`, `gray`, that starts with a bold word ("Before.", "After."). From 894 px, three numbered points 64 px apart, starting at 174 px: a 52 px wide `pomegranate` pill, fully rounded, with the number in white `text-3xl-semibold`, then, 16 px on, the point (`text-2xl-bold`) over one sentence (`text-2xl`, `foreground-prominent`), 8 px apart. No footer.

   ⚠️ In Figma, the two frames don't share one treatment: their borders (11.3 and 10.5 px), corners (21.4 and 21.1 px) and inner padding (10 px on the first, none on the second) are raw values, and the arrow's fill is a raw color. To define: one frame for screens on light slides, on the spacing and radius tokens.
36. `content-five-workstreams.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=186-2742)): five workstreams or offerings, each with an icon, a name and a line. Slide 24's composition for five items, with a name and a line in place of a question. On white, a one-line title (`text-7xl-bold`) centered, from 96 px down, with no eyebrow; five columns 544 px wide, three from 241 px down (at 96, 688 and 1280 px) and two from 641 px (at 392 and 984 px), each centered: a 176 px `denim-50` circle holding a 70 px icon slot, then, 32 px below, the name (`text-3xl-bold`) over one or two lines (`text-xl`, `foreground`), 16 px apart, both centered in 406 px. Has the footer.

   ⚠️ In Figma, the circles' corners are a raw 732.6 px, not `radius-full`, and the icon slot is the `Icon slot` component scaled to 70.4 px (its 1.1 px dashed stroke and 8.8 px corners scaled with it). Two of the lines were set 478 and 492 px wide for longer text; the placeholders use 406 px. To do: bind the circles to `radius-full`, and settle the icon size with the brand's icons.
37. `content-figures-columns-headed.png` ([Figma](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=186-2865)): key figures, then the areas behind them, each under a heading: slide 32's second version. On white, the eyebrow and a one-line title from 104 px down, 16 px apart; from 294 px, four figures in 380 px columns 48 px apart, each a 72 px icon in `denim` and, 32 px below, the figure and its caption as on slide 32; from 592 px, three columns 24 px apart with `radius-6` (24 px) corners, each a heading strip in `foreground` (16 / 32 px padding, the area's name in white `text-4xl-bold`, centered) over a `gray-100` body (32 px padding) with three bullets (the [list](#lists) at `text-2xl`, its dot 15 px down, in `foreground-strong`, 8 px apart). The source sits at 916 px (`text-base`, `foreground-muted`). Has the footer.

   ⚠️ In Figma, the heading strips' fill is #222A34 unbound, the value of `foreground`; the corners are raw 24 px, on the top of the strip and the bottom of the body; the captions are #1866F7 unbound, as on slide 32; and the icons are Lucide's, left as icon slots in the design system. Claude Slides drops a radius set on some corners only, so the design system rounds one box around each column and clips it. To do: bind the fills and corners in Figma.

ℹ️ Slides 17 to 25 were designed from outside references, redrawn in the brand's colors, type and components; their source's brands, text and images aren't kept. Slides 26 to 30 were designed in the brand's direction with no outside reference; slides 31 and 32 were adjusted in Figma from slides of the first deck built with the system, their words and figures replaced by placeholders; slide 33 is slide 11 redrawn as cards; slides 34 to 36 were adjusted in Figma from slides of a client deck, their words and screens replaced by placeholders; 36 is slide 24's composition for five items, and 37 is slide 32's second version. A quote on a slide is only one its author approved for use, word for word. In Figma, their charts and icons are the `Chart / Bar`, `Chart / Legend item`, `Roadmap / Bar`, `Icon slot`, `Arrow / Down`, `Tag` and `Service card` components, and the table and points are the `Comparison / Header`, `Comparison / Row`, `Takeaway block` and `Point / Title and text` components, beside `List item` on the Content page.

✅ **Resolved:** the timeline or roadmap pattern has its reference, slide 19.

✅ **Resolved:** the agenda pattern has its reference, slide 22.

✅ **Resolved:** the single column and quote patterns have their references: slide 26, and slides 27 to 30 (on `denim-950`, the spectrum, `amethyst-950` and white).

⚠️ **Gap:** the big numbers (120 to 260 px, and slide 32's 80 px on a 64 px line), the eyebrow's 24 / 28 px and its letter spacing aren't on the type scale or in the tokens.

⚠️ **Gap:** the reference slides hold placeholder and generic text (lorem ipsum, "[Company]"; text from client decks was replaced) and sample figures and chart shapes. They show the composition only: a new slide never reuses their numbers or words as facts.

## Content slide layouts

The reference set comes in three layouts. Each one is a design system component whose preview rebuilds its reference slides as HTML, at Figma's positions, so a new slide starts from working code instead of an image. They're layouts, not templates: a slide takes the reference whose composition fits what it has to say, then changes the words, figures and art.

ℹ️ Their source is the same [Content](https://www.figma.com/design/QPbgTQK6WYk8UcJccYuYXo/archielabs-brand.ds?node-id=84-1142) page; each preview tile names the image of the slide it rebuilds.

1. **ContentSplit:** a panel, full height, beside a white side; dark except on the leader's profile, whose panel is `gray-50`. Slides 1, 2, 9, 13, 14, 15, 16 and 20 of the set (the leader's profile and the product screen put their panel on the right).
2. **ContentDark:** a dark or colored background from edge to edge (`denim-950` or its gradient to `denim-900`, or `amethyst-950`, `gray-800`, `gradient-neutral-dark-1` and `gradient-spectrum-to-bottom-right`), the words on the left or above, the art on the right or below. Slides 4, 5, 6 (dark), 7 (both), 19, 21 and 27 to 29.
3. **ContentLight:** white, or `gray-200`, with color blocks, columns and cards, most of them running to the slide's edges. Slides 3, 6 (light), 8, 10, 11, 12, 17, 18, 22 to 26 and 30 to 37.

**Shared parts,** one CSS for the three layouts:

- **Text:** classes named after the text styles in the tokens (`text-4xl-medium`, `text-7xl-bold`).
- **Big numbers:** `.big` (Geist 650, Figma's automatic line height, 1.3) and `.big-tight` (100%, a figure beside its unit), with the size set on each slide.
- **The eyebrow** and gradient text, **the logo** (a 28 px frame, the PNG 31.4 px high: "Logos" below), **the footer** ("Footer"), **the bulleted list** ("Lists").
- **Charts and diagrams:** SVG shapes with HTML labels over them ("Building slides in Claude Slides"). The person pictogram is the `Pictogram / Person` component drawn as an SVG path; a person split into two halves shows a fraction. The bar chart card is HTML (`.bar-card`, `.plot`, `.bar-group`, `.bar`, `.bar-labels`), each bar's height set from its value, and legends are `.legend` and `.legend-item` with a `.swatch`.
- **Placeholders:** bracketed text and figures written as zeros, an icon slot where the reference has an icon (`.icon-slot`, 48 px with `.lg`), which a deck fills with a Lucide icon from the `Icons` component ("Building slides in Claude Slides", "Icons"), "[Photo]" for a person's photo and "[Product screenshot]" for a product's screen.

✅ **Resolved:** content slides reach claude.ai as three layout components with HTML, as well as the images and descriptions above. Before, they were images and descriptions only, and Claude rebuilt each composition by eye.

⚠️ **Risk:** the line chart's spectrum stroke is an SVG `linearGradient`, untested in Claude Slides. If Slides draws it flat, the line takes `denim`.

## Building slides in Claude Slides

How the patterns above are written as a Claude Slides deck, so Slides draws them as designed. Slides reads ordinary HTML and CSS on its 1920 × 1080 canvas, but drops some of it; these are the brand's answers to what it drops.

- **Tokens:** a color is `var(--<token>)`, each one declared in the deck's CSS with its value from the design system's `tokens.json`.
- **Type:** Geist from Google Fonts as a variable font (`family=Geist:wght@100..900`), so the weights 350, 450, 550 and 650 render.
- **Order:** pinned backdrops (images, color panels, lines) come first in the slide, then the text, or the backdrop paints over the text.
- **Gradient backgrounds:** one `linear-gradient` per box, copied from a `gradient-*` token. A diagonal one runs corner to corner, as Figma draws it: write `to bottom right` for the token's 135deg, `to bottom left` for 225deg and `to top right` for 45deg, keeping its colors and stops; on a 16:9 slide the angle puts the corners off. `gradient-spectrum-logo` is a conic gradient, which Slides can't draw.
- **Mesh backgrounds:** the image `archielabs-gradient-mesh-<n>.png` as an `<img>` pinned at 0, 0, 1920 × 1080, `object-fit: cover`, first in the slide. A CSS `url()` background is dropped.
- **Gradient text** (the eyebrow, the footer's section name): `background: <the gradient>; background-clip: text; -webkit-background-clip: text; -webkit-text-fill-color: transparent`, keeping `color` as the fallback (`brand-prominent`). The text's box must be as wide as its words, `align-self: flex-start` in a flex column or `display: inline-block`: a box that fills the column spreads the gradient past the words, and they show only its first color.
- **Divider number:** the image `divider-number-<NN>.svg` (in the design system's `SlideParts` asset group), 01 to 09, an `<img>` pinned at 164 px from the left and 165 px from the top, at the file's own size (139 px high). Style D's large number is `divider-d-number-<NN>.svg`, 01 to 04, pinned at 472 px from the left and 246 px from the top, 835 px high. Slides has no text outline, and an SVG can't hold live text.
- **Logos:** the PNG files as `<img>`, sized by height with `object-fit: contain`. The files are 3588 × 449 px and hold the whole logo, with the "Labs" badge where it rises 12.1% of the frame's height above Figma's logo frame. So a logo is placed at its frame's top and left, 1.121 × the frame's height, and lifted by the overhang (`margin-top`, or a smaller `top`): the 60 px cover frame is 67.3 px high and 7.3 px higher, the 28 px frame 31.4 and 3.4, the footer's 24 px frame 26.9 and 2.9, the Thank you's 64 px frame 72 and 8. Sized to the frame, the logo comes out 11% small and low.
- **Bullets are blocks:** a list's dot is a painted `<div>` beside the text's `<p>`, never a `<span>` inside it: inside a line, Slides keeps only color, bold, italic and underline, so a sized or painted span disappears ("Lists").
- **Text color on a styled slide:** the slide CSS gives every slide `foreground` text (`section.slide { color }`). A style or background that changes it (a dark Thank you, a dark content slide) sets the color with `section.slide.<style>`, on each text element, or in the section's `style` attribute, never with one class (`.ty-dark { color }`): one class is weaker than `section.slide`, and the text stays `foreground` on the dark background.
- **Shadows:** a CSS `filter: drop-shadow(…)` on the `<img>`, one per Figma shadow (the Thank you's white logo). Its blur is Figma's blur value.
- **Icons:** Lucide's ([lucide.dev/icons](https://lucide.dev/icons/)), each an inline `<svg>` with Lucide's own markup (its 24 × 24 `viewBox`, no fill, its stroke width, round caps and joins), the `stroke` written as the color token's hex value, and `width` and `height` set to the icon's size. Slides draws an inline `<svg>` as an image, so a CSS `color` or `var()` doesn't reach it and `currentColor` doesn't follow the text. Never Slides' own `<x-icon>`: its set isn't Lucide. The design system's `Icons` component holds 60 of them, each one's markup by name: an icon is copied from there, never redrawn or written from memory, and one that isn't there leaves the icon slot. An icon takes the place and size of the reference's icon slot (`.icon-slot`), with Lucide's stroke (2 on its 24 px grid, so 4 px at 48 and 6 px at 72, as Figma draws it). Its color is the reference's: `denim` on light slides, as slides 32 and 37 draw their icons. ⚠️ **Assumption:** on a dark slide, the light color its reference gives its icons, or white when it shows none.
- **Charts and diagrams:** shapes in an `<svg>`, their labels as text placed over it; an SVG's own text doesn't load fonts.
- **Small text:** the brand's 16 and 20 px sizes (the footer's section name, list text) are below Slides' advice of 24 px at least. They follow the brand.

~~⚠️ **Gap:** the reference slides' icons aren't exported, and Slides' own icon set isn't the brand's. A slide that needs one leaves the layouts' icon slot.~~ ✅ **Resolved:** the brand's icons are Lucide's ([lucide.dev/icons](https://lucide.dev/icons/)), which the Figma references (slides 32 and 37) and the Thank you already use; Slides' own `<x-icon>` set isn't used. How an icon is written: "Building slides in Claude Slides", "Icons". ✅ **Resolved:** the design system carries 60 of Lucide's icons, as the `Icons` component: each one's SVG markup by name, in groups (people and organizations, data and AI, security, documents, money and results, time and process, arrows). Their files are Lucide's own, unchanged; the list is the repository's `design-system/icons.json`. An icon that isn't there is added to the list, never written from memory. Only the Thank you's two icons, Lucide's `mail` and `smartphone`, are exported, to `SlideParts`. The `Pictogram / Person` component is drawn as an SVG path in the layout components ("Content slide layouts").

## Changing a slide's design on request

In a deck, someone on a slide can ask for a new design for it without saying which: "give me another version", "refresh", "swap design", "try another layout", "convert to dark", "make it light". These are the rules for those requests. Claude Slides tells Claude which slide the person is on (its id and title); this section says what the new design is.

**Finding the slide's design.** Every slide in the design system's previews carries `data-ref`, the name of its reference image without `.png` (`content-about`, `cover-dark`, `divider-b`, `thank-you-light`). A slide copied from a preview keeps it. A slide without it is matched to the reference it looks most like, from the descriptions in "Content slides: the reference set".

**For every request:**

- **The slide is replaced in place:** same id, same position in the deck. Asked to go back, Claude restores it as it was before the change.
- **The content stays:** the eyebrow, title, words, figures, sources, the footer's section name and page number, and the person's own edits. Nothing is invented to fill a design, and nothing is dropped to fit one: a design that can't hold the content is skipped.
- **Repeated parts follow the content:** a design's cards, columns, points or figures are repeated or removed to match the slide's count.
- **The new `data-ref`** names the design used, and the reply says which one it is.
- **Every text is checked against its background** before the change is handed over: render the slide, and read each text element's computed color. On a dark background no text may be `foreground` (#1B212D) or another dark gray; on a light one no text may be `white`. A text that fails takes the tone's color below, set as "Text color on a styled slide" says.

**Another version** ("another version", "refresh", "swap design", "try another layout"): the next design with the slide's purpose, in the order listed below, starting after its current one and going back to the start after the last. Asking again moves on to the next. A slide that fits several purposes takes the one its content shows most.

- **Key figures:** 1, 2, 3, 10, 18, 32, 37.
- **Sizes, shares and ratios:** 3, 4, 5, 6 (dark, light), 9.
- **Change over time and charts:** 7 (both), 8, 17, 18, 21.
- **Points, reasons or principles:** 11, 33, 12, 13, 17, 25, 26, 36.
- **Questions or topics for the audience:** 14, 15, 24.
- **Plans, phases and history:** 8, 19, 31.
- **Who we are and people:** 16, 23, 31, 32.
- **A product or project:** 20, 35.
- **Options compared:** 34.
- **Agenda:** 22.
- **Quote:** 27, 28, 29, 30.
- **Cover:** the five styles, Light, Dark, Spectrum 1, 2 and 3. **Section divider:** styles A to D, keeping the section's accent. **Thank you:** Light, Dark and Spectrum 1.

A purpose with one design (the agenda, options compared) has no other version: Claude says so and offers a dark or light one.

**Dark** ("convert to dark", "dark version", "make it dark"):

- **Cover:** Dark, Spectrum 1, 2 or 3, picked at random. **Thank you:** Dark or Spectrum 1, at random.
- **A content slide keeps its composition** on a dark background picked at random from the content slides' dark set, not the one it has now: `denim-950`, the `denim-950` to `denim-900` gradient (top to bottom), `amethyst-950`, `gray-800`, `gray-900`, `gradient-neutral-dark-1` and `gradient-deep-denim`.
- **Colors on the dark background,** as the dark references draw them:
  - The title and text take `white`, and `foreground-muted` text takes `slate-300`.
  - The eyebrow takes `white`.
  - A key phrase in the title takes `cerulean`: `amethyst-500` on `amethyst-950`, `gray-400` on `gray-800`.
  - Bullet dots take `white`.
  - A chart's lines take `white` and its areas the series color at 25% ("Charts" above).
  - The footer gives way to the white corner logo, top left at 112 px.
- **A split slide** (a panel beside a white side) changes its panel: a light panel takes a dark background from the set.

**Light** ("convert to light", "light version", "make it light"):

- **Cover:** Light. **Thank you:** Light.
- **A content slide keeps its composition** on `white` or `gray-200`, picked at random, not the one it has now.
- **Colors on the light background:**
  - The title and text take `foreground`, and `slate-300` text takes `foreground-muted`.
  - The eyebrow takes `gradient-spectrum-to-right`, as gradient text.
  - A key phrase loses its color.
  - Bullet dots take the text's color.
  - A chart's lines and areas take its series colors, `denim` first ("Charts" above).
  - The corner logo takes `archielabs-logo-gradient-black.png`; a slide with a chart or cards takes the footer instead ("Footer").
- **A split slide's** dark panel takes `gray-50`, as on the leader's profile (16), with its text in `foreground`.

A slide already in the tone asked for keeps it. Claude says so and offers another version.

✅ **Resolved:** a request for a new design on the slide the person is on replaces that slide in place. "Another version" moves through the designs that share the slide's purpose. "Dark" and "light" keep the composition on a background picked at random from the brand's dark or light set.

⚠️ **Gap:** only some content slides have a design in both tones (the pictogram, slide 6; the quote, 27 to 30), so dark and light versions of the others follow the color rules above, not a design. A part the rules don't cover keeps its colors: a light card, a gray line, a chart's series. Claude names those parts in its reply so the person can check them. To define in Figma: dark and light designs for the slides where the rules don't read well.

⚠️ **Risk:** Claude Slides decides when to read the design system during a revision. To find these rules, a deck built with the system starts its `project/deck.css` with a comment that names the Archie Labs Design System and this section, and each slide keeps its `data-ref`. Untested: whether Claude reads them before a "dark" or "another version" request without being told to use the design system.

## Still to define

From the list in [PRD.md](../../PRD.md), "Presentations", nothing below is designed yet:

- Margins and grid as a rule (the content slides start 112 px from the edges, the cover and dividers 160 px).
- Typography hierarchy as a rule, and content density.
- Background treatments as a rule: when to use which cover style, divider style and dark or light content slide.
- Headers.
- Image placement.
- Chart, table and diagram styling as a rule (the reference set shows charts, no tables; of tables, only the color of their values is set, in "Tables" above).
- Alignment and composition.
- Narrative and presentation structure.
- The slide patterns no reference covers yet: executive summary, image and text, case study.
