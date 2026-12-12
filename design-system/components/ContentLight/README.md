# ContentLight

The content slide on white (or `gray-200`), where color blocks, columns and cards carry the structure, most of them running to the slide's edges. Its preview rebuilds the nineteen reference slides of this kind, as HTML to start from.

Its rules are in `slides.md`, "Content slide layouts" and "Content slides: the reference set"; its source is the Content page of Figma's `archielabs-brand.ds`. The images of the slides as designed are in `assets/SlideReferences/`, named in each tile's caption.

## Using it in a Claude Slides deck

1. **Pick the slide by what it has to say,** from the captions: a market size in figures, phases along a curve, one word with a figure and bars, four points that build to one (in columns or cards), four steps or principles, a ratio of people, features and the chart they explain, two figures and the chart behind them, our history with the industries we serve and what we do, key figures and the areas behind them, options compared in a table with what it means, before and after in two screens and three points. If none fits, see ContentSplit and ContentDark.
2. Copy the slide CSS from the preview, between "Slide CSS" and "end of slide CSS", into the deck's CSS once, and the chosen `<section class="slide">` into the slide.
3. **Replace every bracketed text and every 0 figure.** They're placeholders: never invent a figure, a price or a name, and leave the placeholder when it isn't given. "Word" on the big-word slide is one too, and so is each "[Product screenshot]" frame: it takes a real screen given for the deck, as an `<img>` in the `.shot` box, or stays a placeholder. In a table, every value stays in `foreground`, never a lighter gray (`slides.md`, "Tables").
4. **Bars, the curve and the people show real proportions:** set each bar's height from its value (on the big-word slide its track is 786 px; in the bar chart card the tallest bar is 500 px), redraw the curve through the real points, and color the people to the real ratio. The bar chart card takes one to three series in `denim`, `cerulean` and `amethyst`, each named in the legend, and one label under each group.
5. **Bulleted lists** use `.list`, `.li` and `.li-dot`, as `slides.md`, "Lists" says: each point a `<div class="li">` holding the dot, `<div class="li-dot"></div>`, then the text in a `<p>`. Never the dot as a `<span>` inside the text: Claude Slides drops it.
6. **Positions are Figma's,** in px on the 1920 × 1080 canvas; content stays 112 px from the edges.
7. The footer appears where the reference has it (the big word, the four cards, the two bar charts, the comparison table; not the before and after); its section name and page number are set for each slide. Logos: `assets/Logos/archielabs-logo-gradient-black.png`.
