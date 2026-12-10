# Changelog

Meaningful changes to the Archie Labs Brand & Communications System: brand standards, templates, generation capabilities and system behavior. Newest first. Versioning and releases follow [CONVENTIONS.md](CONVENTIONS.md), "Versioning".

## Unreleased

### Added

- [PRD.md](PRD.md): the system's specification, from purpose and users to the MVP, roadmap and success criteria.
- The core documentation: [README.md](README.md), [CLAUDE.md](CLAUDE.md), [DESIGN.md](DESIGN.md), [CONVENTIONS.md](CONVENTIONS.md), [ARCHITECTURE.md](ARCHITECTURE.md), [DECISIONS.md](DECISIONS.md) and this changelog.
- The [project brief](documents/project-brief.md) for leadership.
- Format rules: 16:9 presentations, portrait US Letter documents, PDF as the main way deliverables are shared.
- Brand identity: Archie Labs has its own, separate from Archie's. The name is always written "Archie Labs".
- The brand guide in the MVP: a claude.ai artifact, generated from the repository, where people see the brand.
- Figma (`archielabs-brand.ds`): the four Archie Labs main colors, #0F9EFE, #1866F7, #9200BA and #CD0004, each in a 50–950 scale as `primitives` variables and on the Color page; and `color/gray`, naming gray-900.
- Figma (`archielabs-brand.ds`): the semantic color roles in the `semantic` collection: `colors/tone/*` (brand, accent, emphasis, highlight, neutral, info, destructive, and `danger` as a deprecated alias of destructive) `colors/foreground/*`, `colors/background/*` and `colors/card/*` (which points to background), all aliases of `primitives`. success and warning are pending.
- Figma (`archielabs-brand.ds`): 26 gradient paint styles on the Styles page (`gradient/spectrum`, `cerulean-amethyst`, `denim-amethyst-pomegranate`, `deep`, `soft`, `mesh` and `neutral`). The linear ones keep their stops linked to the color variables, except the six neutral grays.
- Figma (`archielabs-brand.ds`): the 55 text styles use Geist and take their font, weight, size, line height and paragraph gap from the file's own variables, and a Typography page shows each one with its name, specs and a sample.
- [assets/](assets/): the three mesh gradient images (1920 × 1080 PNG) and seven logo variants from Figma's Logos page, as SVG and PNG (the two with the gradient wordmark are PNG only), and the mark as PNG.
- [deliverables/presentations/SPEC.md](deliverables/presentations/SPEC.md): the presentation specification, started with the slide footer from Figma's `Footer` component (logo; section name, divider and page number), in token names.
- Figma (`archielabs-brand.ds`): the `Footer` component on the Footer page, with `Section name` and `Page number` as text properties.
- Figma (`archielabs-brand.ds`): the `List item` component (Content page) for slide bullets, a 6 px dot flush with the text's left edge; the `list-gap` variable (8 px), and the same list spacing in every text style.
- [foundations/tokens.json](foundations/tokens.json): `list-gap`, 8 px, the space between list items. [deliverables/presentations/SPEC.md](deliverables/presentations/SPEC.md): "Lists".
- [foundations/](foundations/): the tokens, synced from Figma (`archielabs-brand.ds`), in the Archie Labs Design System's format: 141 colors (the four main colors and their scales, gray, slate, and the roles as aliases), Geist with 55 text styles, spacing, radius, shadows and 23 gradients; and a README. Committed so the design system can read them from GitHub.

### Changed

- Amethyst's and pomegranate's main colors moved to darker steps of their scales: #AD16DB (600) to #9200BA (700), and #EE221B (500) to #CD0004 (600). Every role, gradient and the footer built on them follows. White text on pomegranate now reaches 5.8:1.
- Tokens resynced from Figma: `neutral-subtle` and `neutral-muted` are one step darker (gray-100, gray-200); `leading-5xl` and the `text-5xl` styles have a 56 px line height; every `deep` and `soft` gradient and `gradient-spectrum-to-bottom-right` have new stops; `gradient-spectrum-to-left` and six `gradient-neutral-*` gradients are new.

- No approval step: brand standards, assets, tokens and new deliverable types are approved by default. The two approvers' review and the rule protecting approved asset files are gone. Albert Santalo still provides the statement-of-work clauses.
- Tokens are stored in the Archie Labs Design System's own format, the exact shape its page reads (each family a list of `{name, value, usage}` entries), with lengths in pixels. Points and the W3C Design Tokens format are dropped.
- Deliverables are made on claude.ai: decks as Claude Slides styled by the Archie Labs Design System, documents as Claude Docs with less of the brand. No PowerPoint or Word templates for now. The brand guide is the Design System artifact.

### Removed

- The React component library template: components, styles and tokens in CSS, Storybook, the tsup build, the npm package and its publish workflow, Netlify hosting, the motion system and the control size scale. None of it was specific to Archie Labs.
