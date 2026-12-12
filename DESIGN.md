<!--
Created: Dec 02, 2026
Created by: Julio Caunedo
Last updated: Dec 12, 2026
Latest update: new rules "Slide bullets are blocks, never spans in the text", which fixes bullets missing from decks built in claude.ai, and "The eyebrow's rule sits where Figma draws it, not centered", for the 4 px spectrum rule on slides 5 and 19. Why: Claude Slides drops a sized or painted span inside a line; Figma draws the rule's stroke 2 px above its center line.
Recent updates: Earlier on Dec 12, "A slide style sets its text color where it wins" fixed a Thank you switched to Spectrum 1 whose text stayed dark. On Dec 11, "The cover's logo is inline SVG" fixed the design system's card thumbnail, and "Diagonal gradients run corner to corner" made HTML write diagonal gradients with a corner keyword.
Scope: the overall design language of Archie Labs deliverables, and the design rules a later edit could undo.
Purpose: say how Archie Labs deliverables should look and feel, and keep hard-won rules from being "fixed" back to a worse state.
-->

# Design

This file has two jobs:

1. **The design language:** the principles and the overall expression of the Archie Labs brand in deliverables. It points to `foundations/`, `guidelines/` and each format's SPEC.md for values and details, and never repeats them.
2. **Rules to protect:** design rules that took real decisions to land on, and that a later edit, a design system resync or an agent's "improvement" could quietly undo.

**Add an entry under "Rules to protect"** when a rule could plausibly be changed back by someone who doesn't know why it exists, or when two parts of the system must change together in a way that isn't obvious from either one. Each entry says what the rule is, why it exists, and how to apply or check it. What the system does in general belongs in [PRD.md](PRD.md); the history behind a decision belongs in [DECISIONS.md](DECISIONS.md).

---

## Principles

- **Clarity first.** Each slide or section has one job, and its title says it. Hierarchy shows what matters before the reader reads every word.
- **Evidence, not decoration.** Charts, tables, diagrams and images earn their place by explaining something. Nothing is added to fill space.
- **Consistent, not rigid.** The same brand across every deliverable, with layouts chosen by what the content has to communicate.
- **Built to be edited.** Deliverables use native placeholders, styles and tables, so they keep their design when someone changes the content.
- **Read anywhere.** Every deliverable works on screen, as a PDF and printed.
- **The same bar for everyone.** An internal memo meets the same standard as a client proposal. It's tempting to lower the bar for internal work with no outside audience; this rule stops that.

## Design language

⚠️ **Pending:** the brand's values are in `foundations/` and `assets/` ([PRD.md](PRD.md), "Brand inputs needed"), but the rules for using them aren't written yet. Each part below is written once its material is designed. Until then, agents and people don't invent it.

- **Brand expression:** the character of the Archie Labs brand in deliverables. Archie Labs has its own identity, separate from Archie's. The logo, its mark, three mesh gradient images and the tokens exist; how they're used is still to define.
- **Color usage:** roles (background, text, accent, data) and the combinations to use. Values in `foundations/tokens.json`.
- **Typography:** typefaces, the hierarchy and how each level is used. Values in `foundations/tokens.json`.
- **Composition:** grids, alignment, white space and density. Values in `foundations/tokens.json`; rules in `guidelines/composition.md`.
- **Imagery, icons and graphic elements:** `guidelines/imagery.md` and `guidelines/visual-identity.md`.
- **Data visualization:** `guidelines/data-visualization.md`.
- **Voice and tone:** `guidelines/voice-and-tone.md`.

---

## Rules to protect

### One slide size: 16:9

**Rule:** every deck, slide pattern and example is 16:9 widescreen. No 4:3 or custom sizes.

**Why:** 16:9 is the standard both PowerPoint and Google Slides start with. Designing once for it means a deck looks the same in either tool, and doesn't reflow when it moves between them ([PRD.md](PRD.md), "Formats").

**Check:** a Claude Slides deck's `project/deck.json` has no `"size"` key (`"4:3"` is the only other value it takes), and its slides are on the 1920 × 1080 px canvas. Figma slide frames are 1920 × 1080 too. A `.pptx` export is PowerPoint's Widescreen (13.333 × 7.5 in), and Google Slides' default widescreen (10 × 5.625 in) has the same ratio, so a deck imported there keeps its layout.

### One document page size: portrait US Letter

~~**Rule:** every document template, style and example is laid out for portrait US Letter (8.5 × 11 in). No A4.~~ Suspended while documents are Claude Docs, which set no page size ([PRD.md](PRD.md), "Formats"). It applies again if documents move to Word templates.

**Why:** a single page size keeps one set of document layouts, styles and PDF exports ([PRD.md](PRD.md), "Formats").

### Every deliverable works as a PDF

**Rule:** nothing that carries meaning relies on animations, transitions, video or speaker notes. Fonts are embedded. Links and the table of contents still work after export.

**Why:** PDF is the main way deliverables are shared. Animations, transitions, video and speaker notes don't reach a PDF reader ([PRD.md](PRD.md), "Formats").

### Brand values are copied exactly

**Rule:** a color, size or spacing value is taken exactly as the brand source gives it. It's never rounded to a nearby value, swapped for a similar color, or "normalized" for consistency with another value.

**Why:** a value a little off still looks plausible, so nobody notices until it's compared against the source. In an earlier design system, a deliberate 2px difference between two variants was normalized away and survived until a side-by-side comparison caught it.

**Check:** compare every value in `foundations/` against the source it came from. When two values for the same role differ and that looks like a mistake, ask which one is correct.

### Brand names are never interchangeable

**Rule:** Archie, Archie Core and Archie Labs are three different products and are always written as such. A deliverable about Archie Labs never calls it "Archie", and the reverse. The name is always "Archie Labs": two words, both capitalized. Never "ArchieLabs", "Archie labs" or "Archie-Labs". Lowercase identifiers that readers never see (`archielabs` in file and folder names) are fine.

**Why:** Archie is the AI app builder, Archie Core its backend-only tier, and Archie Labs the professional services arm. Mixing them up confuses clients about what they're buying.

### Decks never set what the design system defines

**Rule:** a deck takes its colors, fonts and assets from the Archie Labs Design System: its tokens as CSS variables, its font files or Google Fonts, its uploaded logos. A slide never writes a raw hex color, a font or an image the design system doesn't define.

**Why:** a value written into a slide doesn't change when the design system changes, so a brand change would leave old values behind in every deck that used them. A value a little off also looks plausible, so nobody notices.

**Check:** every hex color in a deck's `project/deck.css` and slide files is a value of a token in the design system's `tokens.json`, and every font is one the design system lists.

### Figma variables are scoped to what they style

**Rule:** in `archielabs-brand.ds`, every `radius/*` variable in `primitives` is scoped to corner radius only. Font families are scoped to font family, font weights to font weight, and `shadow/*` colors to effect color. Each `shadow/*` effect style takes its color from the `shadow/*` variable of the same name.

**Why:** the radius sizes `radius/0_5` to `radius/8` came over from `archielabs.ds` scoped to gap, so they didn't show in the corner-radius picker and did show among the spacing values. A fresh copy from that file would bring the wrong scopes back.

**Check:** after any copy or resync from `archielabs.ds`, each `radius/*` variable's scopes are exactly `CORNER_RADIUS`, `font-family/*` is `FONT_FAMILY`, `font-weight/*` is `FONT_WEIGHT` and `shadow/*` is `EFFECT_COLOR`, and every layer of each `shadow/*` effect style has its color bound to its variable.

### Line-height variables are pixels

**Rule:** each `line-height/*` variable in `archielabs-brand.ds` is a pixel value for the font size of the same name: Tailwind v4's default leading (`sm` 14 px → 20, `base` 16 → 24, and so on; `6xl` and up equal their font size). Two differ from Tailwind: `xxs` (11 px), which Tailwind doesn't have, is 16; and `5xl` (48 px) is 56, set in Figma, where Tailwind has 48.

**Why:** Figma reads a number variable bound to line height as pixels and has no percent option. A value entered as a ratio or a percent (1.5, 150) would set a 1.5 px or 150 px line height.

**Check:** every `line-height/*` value is larger than its `font-size/*` value up to `5xl`, equals it from `6xl` up, and none is below 10. `line-height/5xl` is 56.

### Main colors stay exact in their scales

**Rule:** each Archie Labs main color is the exact value of one step of its scale: #0F9EFE is `color/cerulean/500`, #1866F7 is `color/denim/600`, #9200BA is `color/amethyst/700` and #CD0004 is `color/pomegranate/600`. `color/cerulean`, `color/denim`, `color/amethyst` and `color/pomegranate` name the main colors: each points to its main step, never a value of its own. The scales were derived in OKLCH (same hue, lightness from about 0.975 at 50 to 0.28 at 950, chroma tapering toward both ends), amethyst's and pomegranate's from their first main colors, #AD16DB (step 600) and #EE221B (step 500), which stay in the scales. A scale can be regenerated as long as its main color's step keeps its exact value.

**Why:** the main color is the brand value. A regenerated or "evened out" scale would shift it by a few units, and every deck would then use a color slightly off the brand without anyone noticing.

**Check:** the four steps above hold exactly those hex values, and their description reads "Archie Labs main color" with the hex; no other step has that description. `color/cerulean` and the other three are aliases of those four steps. On the Color page, the main color's swatch is the circle (corner radius `radius/full`).

### Semantic color roles point to primitives, with deliberate exceptions

**Rule:** in `archielabs-brand.ds`, every variable in the `semantic` collection is an alias, never a raw value. Every group names its base after itself (`brand/brand`, `background/background`, `card/card`) and the color for text on it `on-<group>`. Within `colors/tone`, each family keeps its own role set: brand, accent, emphasis, highlight and neutral have `subtle`, `muted`, `defined`, `prominent`, `strong` and `on-<family>`; info and destructive have `subtle`, `muted`, `prominent`, `strong` and `on-<family>`. `colors/foreground` (text), `colors/background` and `colors/card` (surfaces) are separate groups with `subtle` to `strong`. These exceptions are deliberate:

1. **`on-emphasis` and `on-info` are white,** like every other tone's `on-*` color, by the maintainer's decision. White on cerulean (#0F9EFE) is about 2.9:1, below 4.5:1 for small text and 3:1 for large text. It isn't an oversight, so neither is changed to dark gray (`color/gray/950`, about 6.5:1), which both were first drafted as. Where the text must be readable, white on `emphasis/prominent` or `info/prominent` (cerulean/700) is about 5.6:1. `on-destructive` and `on-highlight` are white at about 5.8:1 on pomegranate (#CD0004), enough for small text.
2. **The status families' fourth role is `prominent`, not `emphasis`.** It sits where the core families' `prominent` sits (step 700), and `emphasis` is already a family's name. archielabs.ds still calls it `emphasis`.
3. **`danger` has no values of its own.** Each of its roles points to the same role in `destructive`, and its descriptions mark it deprecated. It mirrors archielabs.ds's `danger`, which duplicates `destructive` in every mode.
4. **`card` has no values of its own.** Each of its roles points to the same role in `background` (`card/on-card` to `background/on-background`), so cards match the page until someone deliberately changes a card role.
5. **`foreground/on-foreground` is white, and `background/on-background` is the dark text color.** They're opposites by design: the first is text on a foreground-colored (dark) surface, the second text on the background.

**Why:** copying archielabs.ds again, or "making it consistent", would bring back the clashing `emphasis` role or families that drift apart (`danger` from `destructive`, `card` from `background`), or undo a text color chosen on purpose: `on-emphasis` or `on-info` back to dark gray for contrast. Naming the text color on a surface after `foreground` (as `background/on-foreground` once did) made one name mean two opposite colors.

**Check:** `colors/tone/info/on-info` and `colors/tone/emphasis/on-emphasis` both point to `color/white`; no status family has an `emphasis` role; every `colors/tone/danger/*` variable points to its `colors/tone/destructive/*` counterpart and every `colors/card/*` to its `colors/background/*` counterpart; no group other than `foreground` has an `on-foreground`.

### Text styles take every spec from this file's variables

**Rule:** in `archielabs-brand.ds`, each of the 60 text styles (12 sizes, `xs` to `8xl`, each in 5 weights) has its font family, weight, size, line height and paragraph gap linked to the variable of that name in this file's `primitives`. Sizes `xs` to `xl` use `font-family/bodytext`, and `2xl` to `8xl` use `font-family/headline`; both point to `font-family/font` (Geist).

**Why:** the styles came from archielabs.ds still linked to that file's variables. They looked linked, but showed that file's values (Figtree, its line heights) whatever this file's variables said. Pasting styles from archielabs.ds again brings those links back, and with them the descriptions five of the styles carried (`h1`, `h2`, `h3`, `h4`, `Page Title`, `Modal Title`). Those name product screens, and were removed here.

**Check:** no text style is linked to a variable from another file (in the plugin API, `remote` is `false` for every variable in a style's `boundVariables`), each style has all five links, and every style's font is Geist. No style carries one of those product descriptions. On the Typography page, each sample uses the text style its row is named after, so it follows the variables; the name and specs beside it are plain text, updated by hand when a type variable changes.

### Slide bullets are a component, not Figma's list

**Rule:** in `archielabs-brand.ds`, a bulleted list on a slide is a vertical auto-layout of `List item` instances (Content page), with its gap bound to `list-gap`. The bullet is a 6 px dot (`spacing/1_5`), flush with the text block's left edge, its center on the middle of the first line's x-height: 15.7 px down the 28 px `xl` line. Its frame is `line-height/xl` tall, aligned to the top, with a 12.7 px top padding (15.7 minus the dot's radius). Every text style's list spacing is 8, the value of `list-gap`.

**Why:** Figma's native list can't do either: it indents every bullet by a fixed amount, and its bullet is a glyph at the text's size, with no setting to enlarge it. Turning the points back into one text with native bullets brings back the indent and the small bullet. Centering the dot in its frame ("fixing" the odd 12.7) puts it at 14 px, the middle of the line box and of the capitals, which reads high next to lowercase text. 15.7 was measured from Geist's outlined `x` in the `xl/xl` style. A text style's list spacing can't be bound to a variable, so the 8 in the styles is a copy of `list-gap`, kept by hand.

**Check:** in `List item`, the Bullet frame is top-aligned with `paddingTop` 12.7, and the dot's center is 15.7 px below the top of the text. No text on a slide uses Figma's list option (`listOptions.type` is `NONE` for every segment); each list is a frame whose `itemSpacing` is bound to `list-gap`; and every text style's `listSpacing` equals `list-gap`.

### Slide bullets are blocks, never spans in the text

**Rule:** in the design system's slide HTML (and every deck built from it), a bulleted point is a flex row of two blocks: `<div class="li"><div class="li-dot"></div><p>Point</p></div>`. The dot is a painted `<div>` of its own (6 px, `currentColor`, `margin-top: 12.7px` for the 28 px line), the text a `<p>`.

**Why:** Claude Slides keeps only color, bold, italic and underline on a phrase inside a line; a size, padding or paint needs a block of its own. The old markup put the dot as an absolute `<span class="li-dot">` inside the `<p>`, which renders in a browser but is dropped when Claude Slides builds the slide, so points in claude.ai decks showed no bullet. Moving the dot back "into the text" to save a wrapper brings the bug back.

**Check:** `grep -rn '<span class="li-dot"' design-system` finds nothing. In `partials/content-parts.css`, `.li` is `display:flex` with `gap:12px`, and `.li-dot` is `flex:none` with a `margin-top`, not `position:absolute`. A rendered preview shows the dot's center 15.7 px below the top of a 28 px line, as in Figma's `List item`.

### Slide icons carry their color as a hex stroke

**Rule:** an icon on a slide is Lucide's `<svg>` from the design system's `Icons` component, copied as it is, with `currentColor` replaced by the color token's hex value (`stroke="#1866F7"` for `denim`). Its `stroke-width` stays 2. Never `currentColor`, `var(--…)` or a CSS `color` on the icon, and never Slides' own `<x-icon>`.

**Why:** Claude Slides draws an inline `<svg>` as an image, so CSS doesn't reach inside it: an icon left with `currentColor` or a `var()` renders black. Swapping the hex back to a token "to keep one source" brings that back. The stroke width is Lucide's, on its 24 px grid, and scales with the icon as Figma draws it.

**Check:** `scripts/design_system.py build` writes each icon from `assets/icons/lucide/` into `components/Icons/README.md` with `stroke="currentColor"`; that's the copy source, and only the component's preview lets `currentColor` take the CSS color. In a deck's slides, `grep -n 'currentColor\|<x-icon' project/slides/*.html` finds nothing.

### The roadmap's period lines are separate elements

**Rule:** on slide 19 (`content-roadmap`), each dashed period line is its own element: in the design system's preview a 1 px wide `.pin` box with `border-left:1px dashed rgba(255,255,255,.3)` (the last one 2 px), and in a deck a box like it or an `x-connector`. Never one `<svg class="chart">` drawing all five lines over the whole slide.

**Why:** with one drawing for all of them, a person editing a deck in Claude Slides can't select, move or delete one line on its own. The lines were one SVG until Julio changed it on claude.ai (Dec 12, 2026). Going back to one SVG "to keep the dash pattern exact" (6 px dashes 8 px apart, which a CSS dashed border only approximates) brings the problem back.

**Check:** in `design-system/components/ContentDark/preview.html`, the `content-roadmap` section has no `<svg class="chart">`, and five `.pin` boxes at left 113, 537, 961, 1385 and 1807 px, top 520 px, 460 px high.

### The eyebrow's rule sits where Figma draws it, not centered

**Rule:** in `ContentDark`, the rule before an eyebrow (`.eyebrow-rule > span`, 64 px in `gradient-spectrum-to-right`) is top-aligned in the 28 px eyebrow line: 4 px thick, 10 px down (slides 5 and 19); 2 px thick, 12 px down (slide 21, inline).

**Why:** in Figma the rule is a line whose stroke is drawn 2 px above its center, so it sits slightly above the middle of the eyebrow's capitals. Centering it with `align-items:center` puts it 2 px low (1 px for the 2 px rule), which shows against the reference images.

**Check:** `.eyebrow-rule > span` has `align-self:flex-start` and `margin-top:10px`; slide 21's span has `margin-top:12px`. On a render, the rule's rows are 10 to 13 px (12 to 13 on slide 21) below the eyebrow's top, as in `content-roadmap.png`.

### Gradient text needs a box as wide as its words

**Rule:** on a Claude Slides deck, text the design fills with a gradient (the eyebrow, `gradient-spectrum-to-right`; the footer's section name, `gradient-denim-amethyst-pomegranate-to-bottom-left`) is CSS gradient text (`background-clip: text`, `-webkit-text-fill-color: transparent`, `color` as the fallback), and its box hugs the words: `align-self: flex-start` in a flex column, or `display: inline-block`.

**Why:** a text box fills its column by default, so the gradient spreads over the whole width and the words show only its first color, blue. Coloring each letter on its own was tried and dropped: one span per letter uses up Slides' limit of 100 inline marks a slide, and the words break into pieces when edited.

**How to check:** the eyebrow's words run from blue to red, as in Figma's Content page. In the deck's CSS, `.eyebrow` has `align-self: flex-start` and the background-clip lines. Don't take `align-self` out to "make the label full width".

### Section divider numbers are typed text in Figma and images on slides

**Rule:** in Figma's `Section divider` set, the number is a plain text layer named "Number" in each variant, typed over in an instance; it isn't a component property. On a Claude Slides deck, the number is the image `divider-number-<NN>.svg` (style D's large number `divider-d-number-<NN>.svg`) from the design system's `SlideParts` group, at the position SPEC.md gives.

**Why:** a shared `Number` text property sets one value on every variant, so all 16 showed "01" when it was added. On slides, the number is outlined with a gradient stroke, and Claude Slides has neither text outlines nor live text inside an SVG.

**How to check:** each variant of the set shows its own section's digits, and the set's properties are `Title` and `Subtitle` only. On a deck, the divider's number is an `<img>`, not text. A new number (10 and up, or D after 04) is a new export from Figma, not a CSS outline.

### Design system previews name pictures, never upload addresses

**Rule:** a preview in `design-system/components/` points at a picture as `src="{{blob:<Group>/<file>}}"`, with `data-asset="assets/<Group>/<file>"` beside it. `scripts/design_system.py build` puts the upload's `/_blob/<id>` in its place, from `design-system/assets.json`.

**Why:** an upload address changes each time a picture is uploaded again. Written into a preview, it would go stale silently when the picture changes; named, the build always takes the current one, and fails if a picture was never uploaded.

**How to check:** `grep -r "/_blob/" design-system/` finds nothing. Don't paste a preview back from the published design system: its `/_blob/` addresses would replace the names.

### Content layouts share one CSS, written in at build

**Rule:** the three content layout components (ContentSplit, ContentDark, ContentLight) take their shared parts (text classes, `.big`, the eyebrow, the logo, the footer, the list, the icon slot) from one file, `design-system/partials/content-parts.css`. Each preview holds the marker `/* {{include:content-parts.css}} */` in its slide CSS, and `scripts/design_system.py build` puts the file in its place. A part's rule changes in that file only; a layout's own rules sit below the marker in its preview.

**Why:** Claude Slides copies a preview's slide CSS whole, so each published preview needs the parts in full. Three hand-kept copies would drift: a fix to the footer in one layout would leave the other two wrong, with nothing to say so.

**How to check:** `grep -n "include:content-parts" design-system/components/*/preview.html` finds one marker in each of the three, and none of them defines `.big`, `.footer` or `.li` itself. The build fails on a marker whose file is missing.

### Big figures sit where Figma draws them, not where its text box starts

**Rule:** in the content layouts, a big figure (`.big`, line height 1.3) is placed at the top Figma renders it at. When Figma's text box is shorter than the line (stat pair: 200 px "70%" in a 142 px box, 80 px "1.5 : 1" in 57, 260 px "73%" in 185), Figma centers the line on the box, so the HTML top is the box's top minus half the difference: 425, 802 and 587 px, not 484, 826 and 663.

**Why:** copying the box's top from Figma puts the figure 24 to 76 px low, onto the caption under it. Every other big figure has a box as tall as its line, so its top is Figma's.

**How to check:** render the layout preview next to `assets/slide-references/content-stat-pair.png`: the figures and captions line up. When a figure is synced again from Figma, compare its text box height to its font size × 1.3 before taking the top.

### Every logo is placed by the PNG, not Figma's frame

**Rule:** a logo `<img>` is 1.121 × its Figma frame's height and lifted by 0.121 × that height, so the frame's top and left stay Figma's. The known-good code:

- Cover (`SlideCover`, a 60 px frame at 144 px): `.cover-logo { top:144px; height:67.3px; width:538px; margin-top:-7.3px; }`
- Corner logo (`content-parts.css`, a 28 px frame): `.logo { height:31.4px; width:251px; margin-top:-3.4px; }`
- Footer (`content-parts.css`, a 24 px frame centered in the 32 px strip): `.footer-logo { height:26.9px; width:215px; margin-top:-2.9px; }`
- Thank you (`SlideThankYou`, a 64 px frame at 233 px): `.ty-logo { left:677px; top:225px; width:576px; height:72px; }`

**Why:** the "Labs" badge rises above Figma's logo frame (12.1% of its height, and about 1.7% past its right edge), and the exported PNG holds the whole logo, badge included. Sizing the PNG to the frame's height, as Figma's frame values suggest, makes the logo 11% smaller than designed and puts it low.

**How to check:** render a preview over its reference image (`cover-light.png`, `content-four-cards.png` for the footer, `content-growth-curve.png` for the corner logo, `thank-you-light.png`) with a difference blend: the logo's edges line up. When a slide is synced again from Figma, take the logo's frame and apply the factor, never the frame's height as is.

### A slide style sets its text color where it wins

**Rule:** the shared slide CSS gives every slide `foreground` text with `section.slide { color: var(--foreground) }` ([design-system/partials/content-parts.css](design-system/partials/content-parts.css)). A slide style or background that changes the text color sets it on `section.slide.<style>` (as `section.slide.dark` and `section.slide.ty-dark` do), on each text element (as the cover does: `.cover-dark .cover-title`), or in the section's `style` attribute. Never with one class: `.ty-dark { color: white }`.

**Why:** `section.slide` (a tag and a class) outweighs one class, so a one-class rule loses and the text keeps `foreground` on a dark background. It happened on a deck's Thank you switched to Spectrum 1: the background and logo changed, and "Thank you", the name and the contact stayed dark. The previews alone didn't show it, because they don't set a color on `section.slide`; decks copy the shared CSS, which does.

**How to check:** in the previews and in a deck's CSS, every rule that sets `color` on a slide's style class starts with `section.slide.`; `grep -n "^\s*\.ty-\(dark\|spectrum\)[^ ]*\s*[,{]" design-system/components/SlideThankYou/preview.html` finds nothing. On a dark slide, no text renders in `foreground` (#1B212D).

### Diagonal gradients run corner to corner

**Rule:** in HTML, a diagonal gradient is written with a corner keyword, never an angle: `to bottom right` for the tokens at 135deg, `to bottom left` for 225deg, `to top right` for 45deg, keeping the token's colors and stops. The known-good code:

- Spectrum 1 (`SlideCover`, `SlideThankYou`, the spectrum quote): `linear-gradient(to bottom right, #0083D5 3.5%, #0742AC 30%, #9200BA 66.2%, #CD0004 99.5%)`
- Spectrum 2 (`SlideCover`) and the footer's section name: `linear-gradient(to bottom left, #1866F7 3.1%, #9200BA 51%, #CD0004 100%)`
- Deep denim panel (`ContentSplit`) and the roadmap bars (`ContentDark`): `to top right` and `to bottom right`

**Why:** Figma draws these gradients from corner to corner of whatever box they fill, so on a 16:9 slide or a 10:1 bar the angle isn't 135°. The angle in `tokens.json` is the nominal one Figma's sync writes. Written as an angle, the slide's corners came out up to 54 levels off on the Spectrum covers and 25 on the roadmap bars; with the keyword they match within 2.

**How to check:** render the preview over its reference image (`cover-spectrum-1.png`, `cover-spectrum-2.png`, `thank-you-spectrum-1.png`, `content-quote-spectrum.png`, `content-roadmap.png`) with a difference blend: the background is black to the corners. A token value copied into a slide keeps its colors and stops; only the angle becomes the keyword.

### The cover's logo is inline SVG

**Rule:** the design system's cover (`design-system/components/Cover/preview.html`) draws the logo as the inline `<svg class="logo">` copied from `assets/archielabs-logo-white.svg`, not as an `<img>` pointing at an upload. It's the one exception to "Design system previews name pictures, never upload addresses". The box is the PNG's: `.logo { left:215.5px; top:106.7px; width:538px; height:67.3px; }` (the SVG has the same 3588 × 449 bounds, badge included).

**Why:** claude.ai makes the design system's card thumbnail from the cover, and that renderer can't load an uploaded picture. With `{{blob:Logos/archielabs-logo-white.png}}`, the card showed the gradient with a broken image and the alt text "Archie Labs".

**How to check:** `grep -c "<img" design-system/components/Cover/preview.html` gives 0, and the card on claude.ai's artifacts page shows the logo. When the logo changes, copy the new SVG in again (paths only, without its `width`, `height` and `id` attributes).

### The token file keeps the design system's shape and Figma's aliases

**Rule:** `foundations/tokens.json` stays in the exact shape the Archie Labs Design System reads ([ARCHITECTURE.md](ARCHITECTURE.md), "Tokens"). The four main colors and every color role are aliases of the token their Figma variable points to (`"brand": "{denim}"`, `"card": "{background}"`), never a copied hex.

**Why:** the page shows a family it can't read as empty, so converting the file to the W3C format, or to a map of names to values, would blank the design system without an error. And the Figma connector, like the design system's own sync from a design tool, returns colors resolved to hex: a re-sync that writes them as they come would cut the roles off the palette, so a palette change would no longer reach them, and `card` would stop following `background`.

**Check:** every family but `type` is `{"tokens": [...]}`, and `color.tokens` is one list. Every color token that isn't `white`, `black` or a scale step (`denim-600`) has a `{…}` value, 73 in all. Resolving the aliases gives the values Figma shows.
