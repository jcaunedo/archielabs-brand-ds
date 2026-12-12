# Design system agent check

Can an agent that reads only the published Archie Labs Design System answer what a deck author asks? This check gives a fresh agent the files the design system publishes, and nothing else, asks it the questions in `questions.json`, and grades its answers against [deliverables/presentations/SPEC.md](../../deliverables/presentations/SPEC.md).

It's the closest test of what claude.ai's Slides agent can find when it builds a deck. A question that fails names a rule or slide that's missing from what the design system publishes, or written where an agent doesn't find it. It doesn't test building: no slide is generated or rendered.

## When to run it

After a publish that adds or changes a slide, a rule in SPEC.md or a token: before telling anyone the change is in the design system.

## How to run it

In Claude Code, `/ds-agent-check` runs every step and writes the report. By hand:

1. Build: `python3 scripts/design_system.py build`.
2. Prepare, with a folder outside the repository: `python3 scripts/agent_check.py prepare --out <folder>`. It copies the built design system to `<folder>/package/` and writes `<folder>/prompt.md`.
3. Give `prompt.md` to a fresh agent that knows nothing of the repository (in Claude Code, a new subagent, not a fork), and save its JSON reply as `<folder>/answers.json`.
4. Grade: `python3 scripts/agent_check.py grade --out <folder>`. Each question is `pass`, `fail` or `review`; a person (or Claude) reads every `fail` and `review` against SPEC.md before calling it a gap.

The working files stay outside the repository; the script refuses an `--out` inside it.

## The questions

`questions.json` holds about 20 questions in seven areas: picking a slide design (clear cases and look-alikes), naming (the word a deck author would use for a slide), building in Claude Slides, values (tokens and colors), change requests ("another version"), and things the design system doesn't have. Each question has:

- `id`, `area`, `question`: the question, worded as a deck author would ask it, never naming the answer.
- `expected` and `source`: the right answer in words, and the SPEC.md section it comes from.
- `accept`: groups of strings. The answer passes when every group has one of its strings in it (case and spacing ignored). An answer that matches some groups is `review`; none, `fail`.
- `expectNull: true` for something the design system doesn't have: the answer passes when the agent says the files don't say. An answer instead is `review`: it may be invented, or a correct workaround.

**Keeping it current:** when SPEC.md changes a rule or a slide a question covers, update that question's `expected`, `accept` and `source` in the same change. When a change adds a rule or a slide an agent must find, add a question for it. Questions are worded without the answer's name: "four points as rounded cards", not "content-four-columns-cards".

One run of one agent is a sample, not a measurement: a failed question is worth reading, a pass isn't a guarantee.
