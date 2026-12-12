# SectionDivider

The slide that opens a section of an Archie Labs deck: its number, title and subtitle on a dark background, in four styles, A (the default), B, C and D.

Its rules are in `slides.md`, "Section divider"; its source is the `Section divider` component set on the Section dividers page of Figma's `archielabs-brand.ds`. Images of each style at section 01: `assets/SlideReferences/divider-a.png` to `divider-d.png`, and D's other background in each color: `divider-d-cerulean.png`, `divider-d-amethyst.png`, `divider-d-denim.png` and `divider-d-pomegranate.png`.

## Using it in a Claude Slides deck

1. Copy the slide CSS from the preview, between "Slide CSS" and "end of slide CSS", into the deck's CSS, and one `<section class="slide div-…">` into the divider slide. One deck uses one divider style.
2. **The number is an image,** because Claude Slides can't outline text: `assets/SlideParts/divider-number-<NN>.svg` (01 to 09), pinned at 164, 165, 139 px high. Style D adds the large number `assets/SlideParts/divider-d-number-<NN>.svg` (01 to 04), pinned at 472, 246, 835 px high, before the text.
3. **Each section has an accent:** 01 `cerulean`, 02 `amethyst`, 03 `denim`, 04 `pomegranate`. It colors B's panel and edge, C's line, and D's background (`#111B28` to the accent's 950 step). The preview shows section 01.
4. **Style D has a second background:** one main color, its 950 step at the top to its 800 step at the bottom (`bg-cerulean`, `bg-amethyst`, `bg-denim` or `bg-pomegranate` on the section, beside `div-d`). Any of the four, whatever the section's number; the number images and the text stay as they are.
5. **Style A's lines** change with each section; the preview's are section 01's. For another section, take their positions from the image of that section in Figma, or keep 01's and say so.
6. Replace the bracketed title and subtitle. Section dividers have no footer.
