#!/usr/bin/env python3
"""Check the brain against the rules in AGENTS.md. Rules only, no model.

    python3 tools/lint.py                       # check every wiki page and raw/, then rebuild index.md
    python3 tools/lint.py wiki/reasons/x.md     # check some pages only (raw/ and the index are left alone)
    python3 tools/lint.py --pipeline ../Citely-By-SignaluX   # also compare raw/ with the pipeline repo's files

For every wiki page it checks:
  - the top of the page has title, summary, updated (a date), written_by and approved_by
  - every paragraph, list line and table row links to a source in raw/
  - every linked file exists, and so does the section the link points to
  - words inside "quotes" really appear in a linked source
  - every number on a line appears in a linked source
  - links to other wiki pages work
  - the page is 600 words or fewer
For raw/ it checks:
  - every file listed in raw/README.md exists and matches its sha256 (first 12 characters)
  - no file in raw/ is missing from raw/README.md
  - with --pipeline, each copy still matches the pipeline repo's file
Then index.md is rebuilt: one line per page, from each page's own summary, under 200 lines.
"""
import datetime
import glob
import hashlib
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FOLDERS = [("reasons", "Reasons"), ("fix-types", "Fix types"),
           ("page-types", "Page types"), ("judgment", "Judgment")]
MAX_WORDS, MAX_INDEX = 600, 200
NEED = ["title", "summary", "updated", "written_by", "approved_by"]
PIPELINE_FILES = {   # raw file -> the same file in the pipeline repo
    "rules/v3.md": "source-of-truth/v3.md",
    "rubric/rubric-v1.md": "rubric/rubric-v1.md",
    "studies/aeo-evidence-pack-phase1.md": "docs/research/aeo-evidence-pack-phase1.md",
}
_cache = {}


def slug(heading):
    s = re.sub(r"[*_`]|\[([^\]]*)\]\([^)]*\)", lambda m: m.group(1) or "", heading.strip().lower())
    s = re.sub(r"[^\w\- ]", "", s)
    return s.replace(" ", "-")


def norm(s):
    s = s.lower().replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
    s = re.sub(r"[*_`>|#]", "", s)
    return re.sub(r"\s+", " ", s)


def source(path):
    """Text of a raw file, and the set of anchors its headings make."""
    if path not in _cache:
        text = open(path, encoding="utf-8").read()
        anchors, seen = set(), {}
        for h in re.findall(r"^#{1,6} (.+)$", text, re.M):
            a = slug(h)
            n = seen.get(a, 0)
            seen[a] = n + 1
            anchors.add(a if n == 0 else "%s-%d" % (a, n))
        _cache[path] = (norm(text), anchors)
    return _cache[path]


def front(text):
    m = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if not m:
        return {}, text
    meta = {}
    for line in m.group(1).split("\n"):
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    return meta, m.group(2)


def check_page(page, root=ROOT):
    errors = []
    rel = os.path.relpath(page, root)
    here = os.path.dirname(page)
    text = open(page, encoding="utf-8").read()
    meta, body = front(text)
    for k in NEED:
        if k not in meta or (k != "approved_by" and not meta[k]):
            errors.append("top of page: `%s` is missing" % k)
    if meta.get("updated") and not re.fullmatch(r"\d{4}-\d\d-\d\d", meta["updated"]):
        errors.append("top of page: `updated` must be a date like 2026-12-19")
    words = len(re.sub(r"\]\([^)]*\)", "]", body).split())
    if words > MAX_WORDS:
        errors.append("%d words; the limit is %d. Split the page or cut" % (words, MAX_WORDS))
    in_code = False
    for n, line in enumerate(body.split("\n"), text[:len(text) - len(body)].count("\n") + 1):
        s = line.strip()
        if s.startswith("```"):
            in_code = not in_code
            continue
        if in_code or not s or s.startswith("#") or s.startswith("See also") or re.fullmatch(r"\|[\s:|-]+\|", s):
            continue
        raw, texts = [], []
        for href in re.findall(r"\]\(([^)\s]+)\)", s):
            if re.match(r"https?:", href):
                continue
            path, _, anchor = href.partition("#")
            full = os.path.normpath(os.path.join(here, path))
            if not os.path.exists(full):
                errors.append("line %d: the link `%s` goes nowhere" % (n, href))
                continue
            if os.sep + "raw" + os.sep in full:
                src_text, anchors = source(full)
                raw.append(full)
                texts.append(src_text)
                if anchor and anchor not in anchors:
                    errors.append("line %d: `%s` has no section `#%s`" % (n, os.path.relpath(full, root), anchor))
        if not raw:
            errors.append("line %d: no source. Every line that states a fact links to a file in raw/" % n)
            continue
        plain = re.sub(r"\[([^\]]*)\]\([^)]*\)", "", s)      # the claim, without its source labels
        for q in re.findall(r'["“]([^"”]+)["”]', plain):
            if not any(norm(q).strip(" .,!?") in t for t in texts):
                errors.append('line %d: the quoted words "%s" are not in the linked source' % (n, q[:70]))
        claim = re.sub(r"\d{4}-\d\d-\d\d", "", re.sub(r"^\s*[-*]?\s*\d+\.\s", "", plain))   # dates and list numbers are not facts
        for num in set(re.findall(r"(?<![\w.])\d[\d,]*(?:\.\d+)?(?![\w])", claim)):
            bare = num.rstrip(",")
            if not any(re.search(r"(?<![\d.])%s(?![\d])" % re.escape(bare), t) for t in texts):
                errors.append("line %d: the number %s is not in the linked source" % (n, bare))
    return rel, meta, errors


def sha12(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()[:12]


def check_raw(root=ROOT, pipeline=None):
    """raw/README.md lists every source with its hash. Files must match the list, and the list must hold every file."""
    errors = []
    readme = os.path.join(root, "raw", "README.md")
    if not os.path.exists(readme):
        return ["raw/README.md is missing"]
    listed, section = {}, None
    for line in open(readme, encoding="utf-8").read().split("\n"):
        h = re.match(r"^## (\S+)/\s*$", line)
        if h:
            section = h.group(1)
            continue
        if line.startswith("## "):
            section = None
        if section and line.startswith("| `"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            m = re.search(r"`([0-9a-f]{12})`", cells[-1])
            if m:
                listed["%s/%s" % (section, cells[0].strip("`"))] = m.group(1)
    for name, want in sorted(listed.items()):
        path = os.path.join(root, "raw", name)
        if not os.path.exists(path):
            errors.append("raw/%s is listed in raw/README.md but the file is missing" % name)
        elif sha12(path) != want:
            errors.append("raw/%s does not match its hash in raw/README.md (listed %s, file %s). Raw files are never edited" % (name, want, sha12(path)))
    for path in glob.glob(os.path.join(root, "raw", "*", "*")):
        name = "%s/%s" % (os.path.basename(os.path.dirname(path)), os.path.basename(path))
        if name not in listed:
            errors.append("raw/%s is not listed in raw/README.md" % name)
    if pipeline:
        for name, theirs in PIPELINE_FILES.items():
            mine, other = os.path.join(root, "raw", name), os.path.join(pipeline, theirs)
            if not os.path.exists(other):
                errors.append("--pipeline: %s not found in the pipeline repo" % theirs)
            elif os.path.exists(mine) and sha12(mine) != sha12(other):
                errors.append("raw/%s differs from the pipeline repo's %s. Ingest the new version" % (name, theirs))
    return errors


def build_index(pages, root=ROOT):
    lines = ["# Index", "", "One line per wiki page. Read this first, then open only the pages you need.", ""]
    if not pages:
        lines += ["Nothing here yet. Pages are added as each stage is built.", ""]
    for folder, label in FOLDERS:
        mine = sorted((rel, meta) for rel, meta in pages if rel.split(os.sep)[1] == folder)
        if not mine:
            continue
        lines += ["## " + label, ""]
        for rel, meta in mine:
            lines.append("- [%s](%s): %s" % (meta.get("title", rel), rel.replace(os.sep, "/"), meta.get("summary", "")))
        lines.append("")
    out = "\n".join(lines).rstrip() + "\n"
    with open(os.path.join(root, "index.md"), "w", encoding="utf-8") as f:
        f.write(out)
    return out.count("\n")


def main():
    argv, pipeline = sys.argv[1:], None
    if "--pipeline" in argv:
        i = argv.index("--pipeline")
        pipeline = os.path.abspath(argv[i + 1])
        argv = argv[:i] + argv[i + 2:]
    args = [os.path.abspath(a) for a in argv]
    everything = not args
    pages = args or sorted(p for p in glob.glob(os.path.join(ROOT, "wiki", "*", "*.md"))
                           if os.path.basename(p) != "README.md")
    bad, seen = 0, []
    if everything:
        raw_errors = check_raw(ROOT, pipeline)
        if raw_errors:
            bad += 1
            print("raw/")
            for e in raw_errors:
                print("  " + e)
    for p in pages:
        rel, meta, errors = check_page(p)
        seen.append((rel, meta))
        if errors:
            bad += 1
            print(rel)
            for e in errors:
                print("  " + e)
    if everything:
        n = build_index(seen)
        if n > MAX_INDEX:
            bad += 1
            print("index.md is %d lines; the limit is %d" % (n, MAX_INDEX))
        print("index.md rebuilt: %d pages, %d lines" % (len(seen), n))
    print("%d pages checked on %s, %d with problems" % (len(pages), datetime.date.today(), bad))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
