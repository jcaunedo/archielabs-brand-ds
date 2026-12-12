# SlideParts

Pieces of the slide patterns that Claude Slides can't draw as text, exported from Figma as SVG: the outlined numbers of the section divider, and the icons of the Thank you and content slides.

- `divider-number-01.svg` to `divider-number-09.svg`: the section number, two digits, outlined with a 4 px stroke in `gradient-spectrum-to-right`. On every divider style, as an `<img>` pinned at 164 px from the left and 165 px from the top, at the file's own size (139 px high, 181 to 231 px wide).
- `divider-d-number-01.svg` to `divider-d-number-04.svg`: style D's large number, outlined with a 1 px stroke from transparent cerulean to pomegranate, already cropped by the slide's edges. As an `<img>` pinned at 472 px from the left and 246 px from the top, 835 px high, placed before the text.
- `icon-mail-white.svg`, `icon-smartphone-white.svg`, `icon-mail-foreground.svg`, `icon-smartphone-foreground.svg`: the Thank you's contact icons, Lucide's `mail` and `smartphone`, 24 × 24 px, at 60% opacity, in `white` (Dark and Spectrum 1) or `foreground` (Light). As an `<img>` 24 px square, 9 px before the email or phone (`slides.md`, "Thank you").
- `icon-arrow-down-white.svg`: Lucide's `arrow-down`, 24 × 24 px, white. As an `<img>` 24 px square, centered in a 40 px `foreground` circle, between a goal and its explanation (`slides.md`, slide 25, three needs).
- `icon-arrow-right-foreground.svg`: Lucide's `arrow-right`, 111 × 111 px, in `foreground`. As an `<img>` at its own size, between the before and after screens (`slides.md`, slide 35).

Use them as they are: they hold no live text, so a number they don't cover (D after 04, any number after 09) needs a new export from Figma, not an edit.
