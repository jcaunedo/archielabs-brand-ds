#!/usr/bin/env python3
"""Build the Archie Labs Design System (the claude.ai artifact) from this repository.

The repository is the design system's only source. This script assembles the
artifact's `project/` folder in `output/design-system/` (ignored by Git), says
which pictures need uploading, records their uploads, and writes the artifact's
index. Publishing itself is done with the claude.ai artifact tools (Claude Code):
see ARCHITECTURE.md, "Distribution".

Usage:
  python3 scripts/design_system.py build
      Writes output/design-system/project/ (README, tokens, slides.md,
      components, with the shared CSS of design-system/partials/ put in
      place of each /* {{include:<file>}} */ and the Lucide icons of
      design-system/icons.json in place of <!-- {{icons:markup|grid}} -->,
      asset group READMEs),
      files.json (what to publish) and
      to-upload.json (pictures that are new or changed since their upload).
  python3 scripts/design_system.py record GROUP/NAME BLOB_ID
      After uploading a picture, records its blob id, size and hash in
      design-system/assets.json.
  python3 scripts/design_system.py index LIVE_INDEX --by NAME --note TEXT
      Merges the asset groups into the artifact's live design-system.json
      (read just before) and writes output/design-system/project/design-system.json.

Standard library only.
"""

import argparse
import datetime
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "design-system"
ASSETS_JSON = SRC / "assets.json"
SPEC = ROOT / "deliverables" / "presentations" / "SPEC.md"
OUT = ROOT / "output" / "design-system"
PROJECT = OUT / "project"
BLOB_RE = re.compile(r"\{\{blob:([^}]+)\}\}")
RELATIVE_LINK_RE = re.compile(r"\[([^\]]+)\]\((?!https?://)[^)]+\)")
INCLUDE_RE = re.compile(r"/\* \{\{include:([^}]+)\}\} \*/")
PARTIALS = SRC / "partials"


def include(name, into):
    """A shared CSS file from design-system/partials/, put in place of its include marker."""
    part = PARTIALS / name
    if not part.is_file():
        sys.exit(f"{into.relative_to(ROOT)} includes a missing partial: {name}")
    return part.read_text().rstrip("\n")


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_assets():
    return json.loads(ASSETS_JSON.read_text())


def save_assets(data):
    ASSETS_JSON.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def find_file(data, key):
    group, _, name = key.partition("/")
    for g in data["groups"]:
        if g["name"] == group:
            for f in g["files"]:
                if f["name"] == name:
                    return g, f
    sys.exit(f"Not in design-system/assets.json: {key}")


ICONS_JSON = SRC / "icons.json"
ICONS_RE = re.compile(r"<!-- \{\{icons:(markup|grid)\}\} -->")


def icon_svg(name):
    """A Lucide icon's markup on one line: Lucide's own file, without its license comment and class."""
    text = (ROOT / "assets" / "icons" / "lucide" / f"{name}.svg").read_text()
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    text = re.sub(r'\s*class="[^"]*"', "", text)
    text = re.sub(r">\s+<", "><", re.sub(r"\s+", " ", text)).strip()
    return re.sub(r"\s+(/?>)", r"\1", text)


def icons(kind):
    """The Icons component's list (markup by name, for its README) or grid (its preview), from icons.json."""
    data = json.loads(ICONS_JSON.read_text())
    out = []
    for g in data["groups"]:
        if kind == "markup":
            out.append(f"### {g['name']}\n")
            out += [f"- `{n}`: `{icon_svg(n)}`" for n in g["icons"]]
            out.append("")
        else:
            figs = "".join(f"<figure>{icon_svg(n)}<figcaption>{n}</figcaption></figure>" for n in g["icons"])
            out.append(f"<section>\n<h3>{g['name']}</h3>\n<div class=\"grid\">{figs}</div>\n</section>")
    if kind == "markup":
        out.append(f"Source: {data['source']}. ISC License, Copyright (c) Lucide Icons and Contributors.")
    return "\n".join(out).rstrip("\n")


def slides_md():
    """The slide rules: the intro, the spec's list of Figma pages, then the spec's body.

    Links to repository files become plain text (claude.ai can't open them);
    links to Figma stay.
    """
    spec = SPEC.read_text()
    pages = spec[spec.index("**The Figma pages:**"):spec.index("## Slide size")]
    body = spec[spec.index("## Slide size"):]
    intro = (SRC / "slides-intro.md").read_text().rstrip("\n")
    text = intro + "\n\n" + pages + body
    return RELATIVE_LINK_RE.sub(r"\1", text)


def build(_args):
    data = load_assets()
    blobs = {f"{g['name']}/{f['name']}": f.get("blob") for g in data["groups"] for f in g["files"]}
    if OUT.exists():
        shutil.rmtree(OUT)
    PROJECT.mkdir(parents=True)
    written = []

    def write(rel, text):
        dest = PROJECT / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(text)
        written.append({"as": f"project/{rel}", "path": str(dest)})

    write("README.md", (ROOT / "foundations" / "README.md").read_text())
    write("tokens.json", (ROOT / "foundations" / "tokens.json").read_text())
    write("slides.md", slides_md())

    missing = []
    for path in sorted((SRC / "components").rglob("*")):
        if not path.is_file():
            continue
        text = ICONS_RE.sub(lambda m: icons(m.group(1)), path.read_text())
        if path.suffix == ".html":
            text = INCLUDE_RE.sub(lambda m: include(m.group(1), path), text)
            def resolve(m):
                blob = blobs.get(m.group(1))
                if not blob:
                    missing.append(f"{path.relative_to(ROOT)}: {m.group(1)}")
                    return m.group(0)
                return f"/_blob/{blob}"
            text = BLOB_RE.sub(resolve, text)
        write(str(path.relative_to(SRC)), text)

    for g in data["groups"]:
        write(f"assets/{g['name']}/README.md", (ROOT / g["readme"]).read_text())

    to_upload = []
    for g in data["groups"]:
        for f in g["files"]:
            src = ROOT / f["source"]
            if not src.exists():
                sys.exit(f"Missing source file: {f['source']}")
            if not f.get("blob") or f.get("sha256") != sha256(src):
                to_upload.append({"key": f"{g['name']}/{f['name']}", "name": f["name"], "path": str(src), "type": f["type"]})

    (OUT / "files.json").write_text(json.dumps(written, indent=2) + "\n")
    (OUT / "to-upload.json").write_text(json.dumps(to_upload, indent=2) + "\n")
    print(f"Wrote {len(written)} files to {PROJECT.relative_to(ROOT)}/ (list: {(OUT / 'files.json').relative_to(ROOT)})")
    print(f"Pictures to upload: {len(to_upload)} ({(OUT / 'to-upload.json').relative_to(ROOT)})")
    if missing:
        print("Previews name pictures with no upload yet (upload, record, then build again):")
        for m in missing:
            print("  " + m)
        sys.exit(1)


def record(args):
    data = load_assets()
    _, f = find_file(data, args.key)
    src = ROOT / f["source"]
    f["blob"] = args.blob
    f["size"] = src.stat().st_size
    f["sha256"] = sha256(src)
    save_assets(data)
    print(f"Recorded {args.key}: {args.blob}")


def index(args):
    data = load_assets()
    pending = [f"{g['name']}/{f['name']}" for g in data["groups"] for f in g["files"] if not f.get("blob")]
    if pending:
        sys.exit("Not uploaded yet: " + ", ".join(pending))
    live = json.loads(Path(args.live).read_text())
    if not (live.get("createdOnFiles") or live.get("convertedFrom")):
        sys.exit("The live index has no createdOnFiles or convertedFrom marker: not a design system index.")
    live["groups"] = [g["name"] for g in data["groups"]]
    live["assetGroups"] = {
        g["name"]: {
            "name": g["name"],
            "tile": g["tile"],
            "order": [f["name"] for f in g["files"]],
            "files": {f["name"]: {"name": f["name"], "blob": f["blob"], "size": f["size"], "type": f["type"]} for f in g["files"]},
        }
        for g in data["groups"]
    }
    live["lastChange"] = {
        "by": args.by,
        "at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "via": "Claude Code",
        "note": args.note,
    }
    PROJECT.mkdir(parents=True, exist_ok=True)
    dest = PROJECT / "design-system.json"
    dest.write_text(json.dumps(live, indent=2, ensure_ascii=False) + "\n")
    print(f"Wrote {dest.relative_to(ROOT)}")


def main():
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("build").set_defaults(fn=build)
    r = sub.add_parser("record")
    r.add_argument("key", help="GROUP/NAME, as in design-system/assets.json")
    r.add_argument("blob", help="the upload's blob id")
    r.set_defaults(fn=record)
    i = sub.add_parser("index")
    i.add_argument("live", help="the artifact's design-system.json, read just before")
    i.add_argument("--by", required=True)
    i.add_argument("--note", required=True)
    i.set_defaults(fn=index)
    args = p.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()
