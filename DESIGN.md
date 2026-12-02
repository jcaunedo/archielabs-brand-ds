<!--
Created: Dec 02, 2026
Created by: Julio Caunedo
Last updated: Dec 02, 2026
Latest update: Moved the rules to Claude Slides and Docs: 16:9 is checked in the deck's files and Figma frames; the US Letter rule is suspended while documents are Claude Docs; "Templates never set what the foundations define" became "Decks never set what the design system defines". Why: the PRD moved deliverables to Claude Slides and Docs. Earlier today: archie Labs has its own brand identity, and the name is always written "Archie Labs": the brand-name rule now says so, and the assumption about the spelling is closed. The brand assets are pending, to be created.
Recent updates: Rewritten for the brand and communications system: design principles, the design language (pending approved brand material), and the rules to protect, after the repository was repurposed from a React component library template.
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

⚠️ **Pending:** none of the brand's visual expression is approved yet ([PRD.md](PRD.md), "Brand inputs needed"). Each part below is written once the approved material arrives. Until then, agents and people don't invent it.

- **Brand expression:** the character of the Archie Labs brand in deliverables. Archie Labs has its own identity, separate from Archie's. ⚠️ Pending: its assets are to be created.
- **Color usage:** roles (background, text, accent, data) and approved combinations. Values in `foundations/tokens.json`.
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

**Rule:** a color, size or spacing value is taken exactly as the approved brand source gives it. It's never rounded to a nearby value, swapped for a similar color, or "normalized" for consistency with another value.

**Why:** a value a little off still looks plausible, so nobody notices until it's compared against the source. In an earlier design system, a deliberate 2px difference between two variants was normalized away and survived until a side-by-side comparison caught it.

**Check:** compare every value in `foundations/` against the approved source it came from. When two values for the same role differ and that looks like a mistake, ask which one is correct.

### Brand names are never interchangeable

**Rule:** Archie, Archie Core and Archie Labs are three different products and are always written as such. A deliverable about Archie Labs never calls it "Archie", and the reverse. The name is always "Archie Labs": two words, both capitalized. Never "ArchieLabs", "Archie labs" or "Archie-Labs". Lowercase identifiers that readers never see (`archielabs` in file and folder names) are fine.

**Why:** Archie is the AI app builder, Archie Core its backend-only tier, and Archie Labs the professional services arm. Mixing them up confuses clients about what they're buying.

### Decks never set what the design system defines

**Rule:** a deck takes its colors, fonts and assets from the Archie Labs Design System: its tokens as CSS variables, its font files or Google Fonts, its uploaded logos. A slide never writes a raw hex color, a font or an image the design system doesn't define.

**Why:** a value written into a slide doesn't change when the design system changes, so a brand change would leave old values behind in every deck that used them. A value a little off also looks plausible, so nobody notices.

**Check:** every hex color in a deck's `project/deck.css` and slide files is a value of a token in the design system's `tokens.json`, and every font is one the design system lists.
