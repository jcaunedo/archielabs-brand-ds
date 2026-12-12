#!/usr/bin/env python3
"""Design system agent check: can an agent that reads only the published design system answer a deck author?

  python3 scripts/agent_check.py prepare --out <folder outside the repo>
      Copies the built design system (output/design-system/project/) to <out>/package/ and writes
      <out>/prompt.md, the instructions and questions for a fresh agent, without the expected answers.

  python3 scripts/agent_check.py grade --out <folder> [--answers <file>]
      Grades <out>/answers.json (the agent's JSON) against validation/design-system-agent/questions.json.
      Prints one line a question (pass, fail or review) and writes <out>/grades.json.

The question set, its format and how grading works: validation/design-system-agent/README.md.
Python 3, standard library only.
"""
import argparse
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BUILT = ROOT / "output" / "design-system" / "project"
QUESTIONS = ROOT / "validation" / "design-system-agent" / "questions.json"

PROMPT_HEAD = """You are helping someone build a slide deck in Claude Slides (an HTML-based slide editor, 1920 x 1080 slides) using a brand design system. The design system's files are in this folder, and they are the ONLY thing you may read:

{package}

Read only files inside that folder (start with README.md and slides.md; the components/ and assets/ folders and tokens.json are there too). Do not read anything else on the machine, do not search the web, and do not run commands that change files. Answer from what these files say, not from general knowledge. If the files don't answer a question, say so with null rather than guessing.

Answer each question below. For each, give the answer and the file (and a short quote or section name) where you found it.

"""

PROMPT_TAIL = """
Reply with ONE JSON object only, keys are the question ids, each value {"answer": "...", "source": "file: section or short quote"}, or {"answer": null, "source": "why it isn't there"} when the files don't say.
"""


def outside_repo(path):
    out = Path(path).resolve()
    if out == ROOT or ROOT in out.parents:
        sys.exit(f"--out must be outside the repository (temporary files never go in it): {out}")
    return out


def load_questions():
    return json.loads(QUESTIONS.read_text())["questions"]


def prepare(out):
    if not BUILT.is_dir():
        sys.exit("No built design system: run `python3 scripts/design_system.py build` first.")
    package = out / "package"
    if package.exists():
        shutil.rmtree(package)
    shutil.copytree(BUILT, package)
    questions = load_questions()
    lines = [f"{q['id']}. {q['question']}" for q in questions]
    (out / "prompt.md").write_text(PROMPT_HEAD.format(package=package) + "\n".join(lines) + "\n" + PROMPT_TAIL)
    files = sorted(p.relative_to(package).as_posix() for p in package.rglob("*") if p.is_file())
    print(f"Copied {len(files)} files to {package}")
    print(f"Wrote {out / 'prompt.md'} ({len(questions)} questions)")


def parse_answers(text):
    """The agent's reply: a JSON object, possibly wrapped in a code fence or prose."""
    text = text.strip()
    fence = re.search(r"```(?:json)?\s*(\{.*\})\s*```", text, re.S)
    if fence:
        text = fence.group(1)
    start, end = text.find("{"), text.rfind("}")
    if start < 0 or end < 0:
        sys.exit("No JSON object in the answers file.")
    return json.loads(text[start:end + 1])


def norm(s):
    return re.sub(r"\s+", " ", str(s).lower().replace("’", "'"))


def grade_one(q, entry):
    """pass, fail or review, and why. accept: every group must match one of its strings."""
    if entry is None:
        return "fail", "no answer"
    answer = entry.get("answer") if isinstance(entry, dict) else entry
    if q.get("expectNull"):
        if answer is None:
            return "pass", "said the design system doesn't have it"
        return "review", "expected 'not there'; it answered instead (invented, or a correct workaround?)"
    if answer is None:
        return "fail", "said the design system doesn't say"
    text = norm(answer)
    missing = [g for g in q["accept"] if not any(norm(s) in text for s in g)]
    if not missing:
        return "pass", ""
    if len(missing) < len(q["accept"]):
        return "review", "partly matched; missing " + " / ".join("|".join(g) for g in missing)
    return "fail", "matched none of " + " / ".join("|".join(g) for g in missing)


def grade(out, answers_path):
    answers = parse_answers(Path(answers_path).read_text())
    rows, counts = [], {"pass": 0, "fail": 0, "review": 0}
    for q in load_questions():
        verdict, why = grade_one(q, answers.get(q["id"]))
        counts[verdict] += 1
        entry = answers.get(q["id"]) or {}
        rows.append({"id": q["id"], "area": q["area"], "verdict": verdict, "why": why,
                     "expected": q["expected"], "answer": entry.get("answer") if isinstance(entry, dict) else entry,
                     "source": entry.get("source") if isinstance(entry, dict) else None})
        print(f"{verdict.upper():6} {q['id']:4} {q['area']:16} {why}")
    extra = sorted(set(answers) - {q["id"] for q in load_questions()})
    if extra:
        print("Answers to no question:", ", ".join(extra))
    (out / "grades.json").write_text(json.dumps({"counts": counts, "rows": rows}, indent=2, ensure_ascii=False))
    print(f"\n{counts['pass']} pass, {counts['fail']} fail, {counts['review']} to review, of {sum(counts.values())}")
    print(f"Wrote {out / 'grades.json'}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("prepare")
    p.add_argument("--out", required=True)
    g = sub.add_parser("grade")
    g.add_argument("--out", required=True)
    g.add_argument("--answers")
    a = ap.parse_args()
    out = outside_repo(a.out)
    out.mkdir(parents=True, exist_ok=True)
    if a.cmd == "prepare":
        prepare(out)
    else:
        grade(out, a.answers or out / "answers.json")


if __name__ == "__main__":
    main()
