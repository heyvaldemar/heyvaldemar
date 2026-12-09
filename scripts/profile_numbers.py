#!/usr/bin/env python3
"""Bring the numbers in this profile to the ones heyvaldemar.com publishes.

The site keeps three numbers about Vladimir (Docker Hub pulls of aws-kubectl,
articles on Docker's Official Blog, vendor community titles) in
src/data/profile-numbers.json and serves them at
https://heyvaldemar.com/profile-numbers.json. They are taken from their sources
once a day, and a number there only goes up. This script reads that file and
changes two things here, and nothing else:

  readme       the numbers in README.md. A number is the text written right
               before its marker: 1.9M+<!--pn:pulls--> , 11<!--pn:programs--> ,
               nine<!--pn:articles_word--> . The marker comes after the number
               because a line that begins with an HTML comment is read by
               Markdown as raw HTML, link and all. Everything outside the
               numbers is left byte for byte as it was.
  description  the numbers in the repository description (text on stdin, the
               new text on stdout). The words around the numbers stay.

It refuses, changes nothing and exits 1 when the file does not look right
(not JSON, a key missing, `text` not what the numbers say), when it would lower
the pulls or the articles (a number here only goes up), or when a marker has no
number before it. The README keeps what it says.

  profile_numbers.py readme --json profile-numbers.json README.md
  gh api repos/OWNER/REPO --jq .description | profile_numbers.py description --json profile-numbers.json

Tests: python3 -m unittest discover -s scripts
"""

import argparse
import json
import re
import sys

ONES = (
    "zero one two three four five six seven eight nine ten eleven twelve "
    "thirteen fourteen fifteen sixteen seventeen eighteen nineteen"
).split()
TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()
WORDS = {w: i for i, w in enumerate(ONES)}
for _t in range(2, 10):
    WORDS[TENS[_t]] = _t * 10
    for _o in range(1, 10):
        WORDS[f"{TENS[_t]}-{ONES[_o]}"] = _t * 10 + _o

PULL_STEP = 100_000

# What the text before a marker may be, per key.
TOKEN = {
    "pulls": r"\d+(?:\.\d)?M\+",
    "programs": r"\d+",
    "programs_word": r"[a-z]+(?:-[a-z]+)?",
    "articles": r"\d+",
    "articles_word": r"[a-z]+(?:-[a-z]+)?",
}
# README lines the job must find, so a marker lost in an edit is loud.
REQUIRED = ("pulls", "programs", "articles_word")
MARKER = re.compile(r"<!--pn:([A-Za-z_]+)-->")


class Refused(Exception):
    """The numbers stay as they are."""


def number_word(n):
    if not isinstance(n, int) or n < 0 or n > 99:
        return str(n)
    if n < 20:
        return ONES[n]
    tens, rest = divmod(n, 10)
    return TENS[tens] if not rest else f"{TENS[tens]}-{ONES[rest]}"


def pulls_label(floor):
    if not isinstance(floor, int) or floor < 1_000_000 or floor % PULL_STEP:
        raise Refused(f"a pulls floor is a multiple of {PULL_STEP} from 1,000,000 up, got {floor!r}")
    tenths = floor // PULL_STEP
    frac = tenths % 10
    return f"{tenths // 10}{'.' + str(frac) if frac else ''}M+"


def render_text(doc):
    articles = doc["docker_blog_articles"]["count"]
    programs = doc["vendor_programs"]["count"]
    return {
        "pulls": pulls_label(doc["docker_hub_pulls"]["floor"]),
        "articles": str(articles),
        "articles_word": number_word(articles),
        "programs": str(programs),
        "programs_word": number_word(programs),
    }


def load(path):
    """The site's file, or a refusal. `text` must be what the numbers say."""
    try:
        with open(path, encoding="utf-8") as f:
            doc = json.load(f)
    except (OSError, ValueError) as e:
        raise Refused(f"{path} is not the site's JSON: {e}") from None
    try:
        for key in ("docker_hub_pulls", "docker_blog_articles", "vendor_programs"):
            if not isinstance(doc[key], dict):
                raise TypeError(key)
        for key, field in (
            ("docker_hub_pulls", "floor"),
            ("docker_blog_articles", "count"),
            ("vendor_programs", "count"),
        ):
            value = doc[key][field]
            if type(value) is not int or value < 1:
                raise Refused(f"{key}.{field} is {value!r}, not a whole number")
        expected = render_text(doc)
        text = doc["text"]
    except (KeyError, TypeError) as e:
        raise Refused(f"the site's JSON lacks {e}") from None
    if not isinstance(text, dict) or any(text.get(k) != v for k, v in expected.items()):
        raise Refused("the site's JSON: `text` does not say what its numbers say")
    return doc, text


def as_number(key, token):
    """What a number already in the README stands for, to compare it."""
    if key == "pulls":
        whole, _, frac = token[:-2].partition(".")
        return int(whole) * 10 + int(frac or 0)  # tenths of a million
    if token.isdigit():
        return int(token)
    if token in WORDS:
        return WORDS[token]
    raise Refused(f"'{token}' before a pn:{key} marker is not a number")


def apply_text(text, values, only_up=("pulls", "articles", "articles_word")):
    """Replaces each number before a pn marker. Returns (new text, changes)."""
    out, last, changes, seen = [], 0, [], set()
    for m in MARKER.finditer(text):
        key = m.group(1)
        if key not in values:
            raise Refused(f"pn:{key} is not a number the site publishes")
        tok = re.search(rf"(?<![\w.]){TOKEN[key]}$", text[last:m.start()])
        if not tok:
            raise Refused(f"pn:{key}: no number right before the marker")
        start = last + tok.start()
        old, new = tok.group(0), values[key]
        seen.add(key)
        if old != new:
            if key in only_up and as_number(key, new) < as_number(key, old):
                raise Refused(f"pn:{key}: the site says {new}, below {old} here; a number only goes up")
            changes.append((key, old, new))
        out += [text[last:start], new]
        last = start + len(old)
    out.append(text[last:])
    return "".join(out), changes, seen


def update_readme(text, doc_text):
    new, changes, seen = apply_text(text, doc_text)
    missing = [k for k in REQUIRED if k not in seen]
    if missing:
        raise Refused("README.md has no marker for " + ", ".join(f"pn:{k}" for k in missing))
    return new, changes


DESCRIPTION = (
    ("programs", re.compile(r"\b(\d+)( vendor programs)")),
    ("articles", re.compile(r"\b(\d+)( Docker Official Blog articles)")),
    ("pulls", re.compile(r"\b(\d+(?:\.\d)?M\+)( Docker Hub pulls)")),
)


def update_description(text, doc_text):
    """The description's numbers, the words around them untouched."""
    for key, pattern in DESCRIPTION:
        found = pattern.findall(text)
        if len(found) != 1:
            raise Refused(f"the description has {len(found)} places for the {key} number, not one; edit it by hand")
        old = found[0][0]
        new = doc_text[key]
        if old != new and key in ("pulls", "articles") and as_number(key, new) < as_number(key, old):
            raise Refused(f"description {key}: the site says {new}, below {old}; a number only goes up")
        text = pattern.sub(lambda m, new=new: new + m.group(2), text)
    return text


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = p.add_subparsers(dest="mode", required=True)
    r = sub.add_parser("readme")
    r.add_argument("--json", required=True)
    r.add_argument("path")
    d = sub.add_parser("description")
    d.add_argument("--json", required=True)
    args = p.parse_args(argv)
    try:
        _, doc_text = load(args.json)
        if args.mode == "readme":
            with open(args.path, encoding="utf-8", newline="") as f:
                old = f.read()
            new, changes = update_readme(old, doc_text)
            for key, a, b in changes:
                print(f"{key}: {a} -> {b}")
            if not changes:
                print("the README already carries the numbers")
            if new != old:
                with open(args.path, "w", encoding="utf-8", newline="") as f:
                    f.write(new)
        else:
            sys.stdout.write(update_description(sys.stdin.read().rstrip("\n"), doc_text))
    except Refused as e:
        print(f"::error title=numbers kept as they were::{e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
