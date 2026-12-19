#!/usr/bin/env python3
"""Offline tests for tools/lint.py. No network, no model.  Run: python3 tools/test_lint.py | tail -3"""
import importlib.util
import os
import shutil
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
spec = importlib.util.spec_from_file_location("lint", os.path.join(HERE, "lint.py"))
lint = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lint)

passed = failed = 0


def check(name, ok):
    global passed, failed
    if ok:
        passed += 1
    else:
        failed += 1
        print("FAILED:", name)


def errs(path):
    return lint.check_page(path)[2]


def has(errors, words):
    return any(words in e for e in errors)


fx = lambda n: os.path.join(HERE, "fixtures", n)

# the three fixture pages
check("clean page passes", errs(fx("good.md")) == [])
check("bad link is caught", has(errs(fx("bad-link.md")), "goes nowhere"))
check("fake quote is caught", has(errs(fx("fake-quote.md")), "are not in the linked source"))

# other page rules, on pages written into a temp folder
tmp = tempfile.mkdtemp()
src = open(fx("good.md"), encoding="utf-8").read()
link = os.path.relpath(os.path.join(ROOT, "raw", "rules", "v3.md"), tmp)
src = src.replace("../../raw/rules/v3.md", link)


def page(name, text):
    p = os.path.join(tmp, name)
    open(p, "w", encoding="utf-8").write(text)
    return p


check("tmp copy of the clean page passes", errs(page("a.md", src)) == [])
check("a number not in the source is caught", has(errs(page("b.md", src.replace("6.0", "9.7"))), "number 9.7"))
check("a wrong section is caught", has(errs(page("c.md", src.replace("#r004-recently", "#r999-recently"))), "has no section"))
check("a line with no source is caught", has(errs(page("d.md", src + "\n- A claim with no link.\n")), "no source"))
check("a missing header field is caught", has(errs(page("e.md", src.replace("summary:", "notsummary:"))), "`summary` is missing"))
check("a bad date is caught", has(errs(page("f.md", src.replace("2026-12-19", "19 Dec"))), "must be a date"))
long = src + "\n" + "\n".join("- word " * 40 + "[R004](%s#r004-recently-updated-pages-earn-more-chatgpt-citations)" % link for _ in range(10))
check("a page over 600 words is caught", has(errs(page("g.md", long)), "the limit is 600"))
check("a replaced-on date is not read as a number", not has(errs(page("h.md", src + "\n- Replaced on 2026-12-19 by the line below. [R004](%s#r004-recently-updated-pages-earn-more-chatgpt-citations)\n" % link)), "number"))
shutil.rmtree(tmp)

# raw/ rules, on a small copy of the repo
root = tempfile.mkdtemp()
os.makedirs(os.path.join(root, "raw", "rules"))
shutil.copy(os.path.join(ROOT, "raw", "rules", "v3.md"), os.path.join(root, "raw", "rules", "v3.md"))
h = lint.sha12(os.path.join(root, "raw", "rules", "v3.md"))
readme = "# raw/\n\n## rules/\n\n| File | What | From | sha256 |\n| --- | --- | --- | --- |\n| `v3.md` | the 84 reasons | pipeline | `%s` |\n\n## Not in yet\n\n| `x.md` | nothing | nowhere | `000000000000` |\n" % h
open(os.path.join(root, "raw", "README.md"), "w").write(readme)
check("raw/ matches its list", lint.check_raw(root) == [])
open(os.path.join(root, "raw", "rules", "v3.md"), "a").write("edited")
check("an edited raw file is caught", has(lint.check_raw(root), "does not match its hash"))
shutil.copy(os.path.join(ROOT, "raw", "rules", "v3.md"), os.path.join(root, "raw", "rules", "v3.md"))
open(os.path.join(root, "raw", "rules", "extra.md"), "w").write("x")
check("an unlisted raw file is caught", has(lint.check_raw(root), "is not listed"))
os.remove(os.path.join(root, "raw", "rules", "extra.md"))
os.makedirs(os.path.join(root, "pipe", "source-of-truth"))
shutil.copy(os.path.join(ROOT, "raw", "rules", "v3.md"), os.path.join(root, "pipe", "source-of-truth", "v3.md"))
check("--pipeline: same file passes the v3.md check", not has(lint.check_raw(root, os.path.join(root, "pipe")), "differs from the pipeline"))
open(os.path.join(root, "pipe", "source-of-truth", "v3.md"), "a").write("new line")
check("--pipeline: a changed pipeline file is caught", has(lint.check_raw(root, os.path.join(root, "pipe")), "differs from the pipeline"))
shutil.rmtree(root)

# the real repo's raw/
check("this repo's raw/ matches raw/README.md", lint.check_raw(ROOT) == [])

# the index
idx = tempfile.mkdtemp()
n = lint.build_index([("wiki/reasons/r004.md", {"title": "R004", "summary": "Fresh pages"})], idx)
text = open(os.path.join(idx, "index.md")).read()
check("index lists a page with its summary", "- [R004](wiki/reasons/r004.md): Fresh pages" in text)
shutil.rmtree(idx)

print("%d passed, %d failed" % (passed, failed))
sys.exit(1 if failed else 0)
