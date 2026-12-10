# SlideParts

Pieces of the slide patterns that Claude Slides can't draw as text, exported from Figma as SVG: the outlined numbers of the section divider.

- `divider-number-01.svg` to `divider-number-09.svg`: the section number, two digits, outlined with a 4 px stroke in `gradient-spectrum-to-right`. On every divider style, as an `<img>` pinned at 164 px from the left and 165 px from the top, at the file's own size (139 px high, 181 to 231 px wide).
- `divider-d-number-01.svg` to `divider-d-number-04.svg`: style D's large number, outlined with a 1 px stroke from transparent cerulean to pomegranate, already cropped by the slide's edges. As an `<img>` pinned at 472 px from the left and 246 px from the top, 835 px high, placed before the text.

Use them as they are: they hold no live text, so a number they don't cover (D after 04, any number after 09) needs a new export from Figma, not an edit.
