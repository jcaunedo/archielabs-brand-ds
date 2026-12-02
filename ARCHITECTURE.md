<!--
Created: Dec 02, 2026
Created by: Julio Caunedo
Last updated: Dec 02, 2026
Latest update: Added "Technology check" with its first results: python-pptx and python-docx fill .potx and .dotx templates once the content type is swapped on opening, and keep masters, layouts, sizes and styles. Also what claude.ai's sandbox provides according to its built-in skills, and what's still to prove. Earlier today: channels settled: consumers use claude.ai, so a skill's package must carry everything it needs and its code must run in claude.ai's environment. Why: the team works on claude.ai, not in Claude Code.
Recent updates: Rewritten for the brand and communications system: the repository's structure, how its parts work together, distribution, and the technical recommendations. Why: the repository was repurposed from a React component library template (DECISIONS.md).
Scope: how this repository is organized and how its parts (foundations, guidelines, deliverable modules, skills, validation, distribution) work together.
Purpose: let anyone, person or agent, find where a thing lives and what it depends on, and add a format or content type without restructuring the repository.
-->

# Architecture

What the system must do is in [PRD.md](PRD.md). This file covers how the repository delivers it.

## Structure

The repository is organized around shared foundations and one module per deliverable format. Folders marked *planned* don't exist yet. Each is created when its first real content arrives, never as an empty placeholder.

```text
archielabs-brand-ds/
├── README.md            What the system is, and how to use it
├── PRD.md               What the system must do: the authority
├── CLAUDE.md            How Claude works in this repository
├── DESIGN.md            The design language and the rules to protect
├── CONVENTIONS.md       Naming, units, files, versions, writing
├── ARCHITECTURE.md      This file
├── DECISIONS.md         Why significant decisions were made
├── CHANGELOG.md         What changed in each version
│
├── documents/           Project documents for people: briefs, proposals for the team
├── explorations/        Index of claude.ai artifacts used to explore ideas
│
├── foundations/         planned: brand values, machine-readable
│   ├── brand.md             Identity, and what's approved or pending
│   ├── colors.json
│   ├── typography.json
│   ├── spacing.json
│   └── layout.json
├── assets/              planned: approved logo, icon, image and graphic files
├── guidelines/          planned: written rules that need judgment
│   ├── visual-identity.md, composition.md, imagery.md
│   ├── data-visualization.md, accessibility.md
│   └── voice-and-tone.md
├── deliverables/        planned: one module per format
│   ├── presentations/
│   │   ├── SPEC.md          Format rules and layout patterns
│   │   ├── templates/       The .potx master
│   │   ├── examples/        Approved reference decks
│   │   └── generator/       Code that fills the template
│   ├── documents/       The same for Word (.dotx, styles)
│   └── pdf/
│       └── SPEC.md          Export rules. A generator only if a deliverable needs one
├── skills/              planned: create-presentation, create-document, brand-review
├── validation/          planned: automated checks
├── scripts/             planned: packaging and maintenance scripts
└── output/              Generated deliverables. Ignored by Git
```

ℹ️ This refines the starting structure in the project's brief. The changes:

- **`skills/` at the root, not `.claude/skills/`.** Skills are a product the system ships to consumers, packaged for claude.ai and other environments. In this repository `.claude/` holds each person's local Claude Code setup and is ignored by Git. Claude Code reaches the skills through links, one per skill, in `.claude/skills/` ("Distribution").
- **`documents/` and `explorations/` kept.** They hold project material for people (the brief) and the index of explorations. Neither is part of what the system ships.
- **Format modules hold only what they need.** `pdf/` holds a specification only, since PDF is exported from the other two formats. `examples/` holds approved references, never generated output.

## How the parts work together

Each layer reads the one before it and never copies it:

1. **Foundations** define the brand's values once: colors, type, spacing, grids, as format-agnostic tokens with explicit units.
2. **Guidelines** say how to use them where a rule needs judgment: composition, imagery, voice, data visualization, accessibility.
3. **Each format's SPEC.md** adapts foundations and guidelines to its format (slide grid, document styles), and lists its layout patterns. It refers to token names, never to raw values.
4. **Templates** are native Office files (`.potx`, `.dotx`) built from the specification: themes, masters, layouts, placeholders, styles. They're the only place a format's design is drawn.
5. **Generators** fill a template with content. They select layouts and fill placeholders, and never set a color, font or position the template doesn't define.
6. **Skills** are the interface for people and agents. They read the PRD rules, the specification and the foundations, gather inputs, agree the outline, call the generator, and run validation.
7. **Validation** checks the output: automated checks first, then AI review of the rendered pages.
8. **Distribution** packages skills and templates for each channel, built from the repository.

A brand change follows the same path: the token changes in `foundations/`, the templates are updated to match (validation checks that they do), and the packages are rebuilt.

## Distribution

- **Claude Code (maintainer):** works in the repository directly. Each skill in `skills/` is linked into `.claude/skills/` locally.
- **Claude on claude.ai, in the Archie team workspace (consumers, the main channel):** a script in `scripts/` packages each skill with copies of the foundations, specification, template, generator and checks it needs, stamped with the system's version. The package is generated, never edited by hand, and shared with the organization. claude.ai can't read this repository, so the package is all the skill has.
- **Office templates:** the `.potx` and `.dotx` files, versioned, shared where the team keeps templates.

⚠️ **Gap:** the packaging script and the install steps can't be written until the generation technology is settled (below).

## Technical recommendations

ℹ️ Recommendations, not decisions. Nothing is installed. Each one is tested in the technology check ([PRD.md](PRD.md), "Roadmap") before it's adopted, and the result is recorded in [DECISIONS.md](DECISIONS.md).

**Template first.** The maintainer builds the `.potx` and `.dotx` templates natively in PowerPoint and Word: theme colors and fonts, masters, layouts, placeholders, styles. The generator only fills them. This is what keeps deliverables native, editable and faithful to the design, and lets the maintainer change a layout without touching code.

**Candidates for generation:**

- **python-pptx** opens an existing PowerPoint file and adds slides from its own layouts and placeholders, so the template's masters are preserved. It's the leading candidate for presentations. To check: it opens `.pptx` files, so the `.potx` template needs a `.pptx` working copy or a content-type change.
- **PptxGenJS** builds decks from code and can define masters in code, but it can't open an existing template. The design would live in code instead of in a template the maintainer can edit. Not recommended as the main path.
- **python-docx** opens a Word file and writes content with the template's named paragraph, character and table styles. It's the leading candidate for documents. To check: the same `.dotx` handling, and how it handles the table of contents and other fields, which Word normally updates when the file opens.
- **Claude's built-in PowerPoint and Word skills** in claude.ai. To check: whether our skills can rely on them to produce files there, instead of shipping a generator in every package.

**Rendering and PDF.** LibreOffice in headless mode converts `.pptx` and `.docx` to PDF, and a PDF tool turns its pages into images for visual review. To check: how closely LibreOffice's rendering matches PowerPoint and Word with the brand fonts. If it isn't close enough, approved PDFs come from PowerPoint or Word themselves, and LibreOffice is used only for inspection.

**Tokens.** JSON in the W3C Design Tokens format, with explicit units (points, inches, millimeters). No build step until a template or check needs one.

**Validation.** Automated checks read the Office file's XML directly: typefaces and colors against the tokens, slide and page size, required sections, text outside its placeholder, file integrity. AI review covers what code can't judge, from the rendered pages.

**Environment.** One language for generators, checks and scripts. Python, if the technology check confirms python-pptx and python-docx, with dependencies declared in the repository when the first script lands. No web application, database, API or server.

**What the check must prove:**

1. A generated deck keeps every master and layout of the template, opens without repair prompts in PowerPoint, and imports into Google Slides at 16:9.
2. A generated document uses only the template's styles, keeps its design when edited, and has a working table of contents.
3. A PDF export matches its source, with fonts embedded.
4. The brand fonts can be embedded under their licenses.
5. The generator, checks and rendering run inside claude.ai's code execution environment, from a packaged skill, with only what the package and that environment provide.

## Technology check

**In progress.** The local part ran on Dec 02, 2026. The claude.ai part waits on a test package being run there. Each result here is either confirmed by a run or taken from documentation, and says which.

**Confirmed by a local run** (python-pptx 1.0.2 and python-docx 1.2.0, on stand-in templates with no brand):

- Neither library opens a `.potx` or `.dotx` directly: both reject the template's content type. Swapping the content type in memory when the file is opened fixes it, and the template file stays untouched.
- A deck filled this way keeps every master and layout, in the same order, and the 13.333 × 7.5 in slide size. Its slides carry no raw color, font or position.
- A document filled this way keeps portrait US Letter and uses only the template's styles, with no direct formatting. python-docx refuses a style the template doesn't define, so a generator can't invent one.
- A table of contents goes in as a field marked to update. Its entries appear only once Word or LibreOffice updates the field (point 2, still to check).

**From the documentation of claude.ai's built-in PowerPoint and Word skills** (describes the sandbox, not yet confirmed by a run):

- Preinstalled: python-pptx, lxml, defusedxml, Pillow, LibreOffice, Poppler, pandoc, and Node with pptxgenjs and docx. python-docx isn't listed.
- LibreOffice there needs a wrapper script: run directly, it hangs.
- LibreOffice uses a substitute for any font it doesn't have, so a rendering for visual review is only right if the brand fonts travel in the package and are installed first.
- The built-in skills send a request for a deck or document that names no file format to claude.ai's Slides and Docs artifact types. Our skills' descriptions must say they make Archie Labs PowerPoint and Word files, so that requests reach them.

**Still to prove:**

- **On claude.ai (points 3 and 5):** a throwaway test package, kept outside the repository, checks what imports without installing anything, whether LibreOffice renders there, and whether a packaged open-license font is installed, used and embedded in the PDF. It also checks whether the table of contents gets filled.
- **In PowerPoint, Word and Google Slides (points 1 and 2):** the generated deck opens without repair prompts and imports into Google Slides at 16:9; Word opens the document and updates its table of contents.
- **Point 4** waits on the choice of brand typefaces.

⚠️ **Gap:** the maintainer's machine has Word but neither PowerPoint nor LibreOffice. Building the `.potx` natively ("Template first") needs PowerPoint.
