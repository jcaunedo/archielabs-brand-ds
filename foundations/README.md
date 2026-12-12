# Archie Labs

The brand foundations of Archie Labs, Archie's professional services arm (custom builds and consulting): its colors, type, spacing, radius, shadows and gradients as tokens, and its logo and image files. Archie Labs has its own brand, separate from Archie's.

## Logo and images

- **Logo:** seven variants of the full logo and the mark. The full logo: the default (a dark gray wordmark with a red badge), white with a red badge, all white, all red, all black, and two with a gradient wordmark (with a red or a dark badge). The mark is the "A" on its own, in an angular gradient of the four main colors. SVG and PNG; the two gradient logos and the mark are PNG only, because SVG has no angular gradient.
- **Gradient images:** three mesh gradients, 1920 × 1080 PNG.

In the design system, the files are in `assets/Logos/` (for example `assets/Logos/archielabs-logo-gradient-black.png`) and `assets/Gradients/` (`archielabs-gradient-mesh-1.png` to `-3.png`).

## Making presentations

Archie Labs decks are Claude Slides decks, 1920 × 1080, made with this design system. Before making or changing a slide:

1. **Read `slides.md`:** the rules for the footer, lists, the cover, the section divider, the Thank you and content slides, and how each is written so Claude Slides draws it (gradient text, images, the divider numbers).
2. **Start the cover from the `SlideCover` component,** each section opener from `SectionDivider`, and the last slide from `SlideThankYou`. Their previews hold the HTML to copy; style A is the default divider, Light the default cover, and the Thank you takes the cover's style.
3. **Start content slides from the layout components:** ContentSplit (a dark panel beside a white side), ContentDark (dark from edge to edge, with a chart) and ContentLight (white, with color blocks, columns or cards). Their previews rebuild the reference slides as HTML; the images are in `assets/SlideReferences/` (`content-*.png`), described in `slides.md`, "Content slides: the reference set". Pick the slide whose composition fits what it has to say, copy its HTML, and change the words, figures and art; never place a reference image on a slide, and never reuse its sample words or figures.
4. **Use the files by path:** logos from `assets/Logos/`, mesh backgrounds from `assets/Gradients/`, and from `assets/SlideParts/` the outlined divider numbers (`divider-number-01.svg` to `-09.svg`, and `divider-d-number-01.svg` to `-04.svg` for style D) and the Thank you's icons (`icon-mail-*.svg`, `icon-smartphone-*.svg`). Every other icon is a Lucide icon from the `Icons` component, its markup copied into the slide with the token's hex as its stroke (the component's README).
5. **Keep `data-ref` on every slide:** each slide in the previews names its reference (`data-ref="content-about"`, `cover-dark`, `divider-b`). Copy it with the slide's HTML, and start `project/deck.css` with a comment that the deck is made with the Archie Labs Design System. When someone on a slide asks for another version, a dark one or a light one, follow `slides.md`, "Changing a slide's design on request": replace that slide in place, keep its content, and update its `data-ref`.

Geist loads from Google Fonts as a variable font (`family=Geist:wght@100..900`). Never invent a client name, figure, quote, date or team member: leave a visible placeholder.

## Tokens

- **Color:** four main colors, each with a 50–950 scale: cerulean #0F9EFE, denim #1866F7, amethyst #9200BA and pomegranate #CD0004 (working names). Gray and slate scales, with `gray` naming gray-900, white and black. The roles point to them: `brand` (denim), `accent` (amethyst), `emphasis` (cerulean), `highlight` (pomegranate), `neutral` (gray), `info` (cerulean), `destructive` (pomegranate), and `foreground` (text), `background` and `card` (surfaces). Each role has `-subtle`, `-muted`, `-defined`, `-prominent` and `-strong` steps (`info` and `destructive` have no `-defined`), and `on-<role>` for text on it.
- **Type:** Geist, and Geist Mono for code. 60 text styles: 12 sizes from 12 to 104 px (`xs` to `8xl`), each in five weights: normal 350, medium 450, semibold 550, bold 650 and black 900. Sizes `xs` to `xl` use the bodytext family and `2xl` to `8xl` the headline family; both are Geist.
- **Spacing** from 0 to 240 px, plus `space-full`. **List gap:** `list-gap`, 8 px between list items. **Radius** from 0 to 32 px, plus `radius-full`.
- **Shadows:** seven, `shadow-2xs` to `shadow-2xl`. **Gradients:** 23, linear and conic, six of them neutral (light and dark grays), shown with the three mesh images in the `GradientStyles` component. Its README says how to write a diagonal one on a box that isn't square.

## Contrast

- Cerulean (#0F9EFE) is about 2.9:1 on white, so `emphasis` and `info` are for fills and large shapes, not text or small icons. For text or icons in that color, use `emphasis-prominent` or `info-prominent` (cerulean-700).
- `on-emphasis` and `on-info` are white by decision, about 2.9:1 on cerulean. White on cerulean-700 is about 5.6:1.
- White on pomegranate (#CD0004) is about 5.8:1: `on-highlight` and `on-destructive` work for text of any size.
- `background-strong` and `card-strong` are for fills and borders, not surfaces behind text.

## Open points

- The logo's red, #D8402F, isn't in the palettes (pomegranate is #CD0004), and three colors of the gradient wordmark aren't either: #7932E5, #E60034 and #EE4F4A.
- The six `gradient-neutral-*` gradients use grays that aren't in the palette, such as #E2E2E2, #111B28 and #131313.
- `accent` and `accent-prominent` are the same color, #9200BA.
- `highlight` and `destructive` share pomegranate, so a highlight and an error look the same. `info` shares cerulean with `emphasis`.
- There are no `success` or `warning` roles yet: they wait for green and amber palettes.
- `paragraph-gap-5xl` is 24 px, between 36 (`4xl`) and 64 (`6xl`).
- The weights 280, 350, 450, 550 and 650 need Geist loaded as a variable font.

## Where the values come from

`tokens.json` is synced from Figma's variables and styles, in the shape the Archie Labs Design System reads. The four main colors and every role are aliases (`"{denim}"`), as in Figma, so a palette change reaches every role that uses it. Figma's `danger` roles, a deprecated copy of `destructive`, are left out. A value changes in Figma first, then here.
