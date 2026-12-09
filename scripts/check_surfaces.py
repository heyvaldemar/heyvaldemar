#!/usr/bin/env python3
"""Do the profile surfaces carry the numbers the site publishes? Read-only.

Compares three things with https://heyvaldemar.com/profile-numbers.json:

  README   the README of this repository on main (its pn markers)
  daily.dev  the About text on the public profile, https://daily.dev/heyvaldemar

and prints one line saying which one lags. daily.dev has no API, so it is
changed by hand in a browser (the Websites session does it, see the hub); this
only says when that is due. It reads public pages, changes nothing, needs no
token.

  exit 0   both carry the numbers
  exit 2   one lags (the line says which; README first, because daily.dev is
           synced from the README: when the README lags, wait for the
           Profile Numbers workflow, not for daily.dev)
  exit 1   a page could not be read or does not look right

  check_surfaces.py
  check_surfaces.py --json profile-numbers.json --readme README.md --daily page.html

Tests: python3 -m unittest discover -s scripts
"""

import argparse
import json
import os
import re
import sys
import tempfile
import urllib.request

# Next to profile_numbers.py, whichever way this file is started (python -I too).
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import profile_numbers as pn  # noqa: E402

SITE = "https://heyvaldemar.com/profile-numbers.json"
README = "https://raw.githubusercontent.com/heyvaldemar/heyvaldemar/main/README.md"
DAILY = "https://daily.dev/heyvaldemar"

# How the profile README says each number, as plain text.
DAILY_PATTERNS = {
    "programs": re.compile(r"(?<![\w.])(\d+|[a-z]+(?:-[a-z]+)?) vendor community titles"),
    "articles": re.compile(r"Docker Official Blog:?\s+(\d+|[a-z]+(?:-[a-z]+)?) articles"),
    "pulls": re.compile(r"(?<![\w.])(\d+(?:\.\d)?M\+) Docker Hub pulls"),
}


def fetch(source):
    """A URL or a file path -> its text."""
    if re.match(r"https?://", source):
        req = urllib.request.Request(source, headers={"User-Agent": "profile-surfaces-check/1.0"})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.read().decode("utf-8", errors="replace")
        except OSError as e:
            raise pn.Refused(f"{source} could not be read: {e}") from None
    try:
        with open(source, encoding="utf-8") as f:
            return f.read()
    except OSError as e:
        raise pn.Refused(f"{source} could not be read: {e}") from None


def readme_lags(text, doc_text):
    """[(key, in README, on the site)] for each number the README has behind or ahead."""
    _, changes, seen = pn.apply_text(text, doc_text, only_up=())
    missing = [k for k in pn.REQUIRED if k not in seen]
    if missing:
        raise pn.Refused("the README has no marker for " + ", ".join(f"pn:{k}" for k in missing))
    return [(k, old, new) for k, old, new in changes]


def about_text(page):
    """The About text of the public daily.dev profile page, tags removed."""
    m = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', page, re.S)
    if not m:
        raise pn.Refused("the daily.dev page has no __NEXT_DATA__: it changed shape")
    try:
        html = json.loads(m.group(1))["props"]["pageProps"]["user"]["readmeHtml"]
    except (KeyError, TypeError, ValueError):
        raise pn.Refused("the daily.dev page carries no About text where it used to") from None
    if not isinstance(html, str) or not html:
        raise pn.Refused("the daily.dev About text is empty")
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html))


def daily_lags(page, doc_text):
    """[(key, on daily.dev, on the site)] for each number daily.dev has behind or ahead."""
    text = about_text(page)
    out = []
    for key, pattern in DAILY_PATTERNS.items():
        m = pattern.search(text)
        if not m:
            raise pn.Refused(f"the daily.dev About text has no '{key}' number where the README has it")
        have = m.group(1)
        # `articles` is written as a word in the README; the site has both forms.
        want = doc_text["articles_word"] if key == "articles" and not have.isdigit() else doc_text[key]
        if have != want:
            out.append((key, have, want))
    return out


def describe(lags):
    return ", ".join(f"{k} {a} -> {b}" for k, a, b in lags)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--json", default=SITE)
    p.add_argument("--readme", default=README)
    p.add_argument("--daily", default=DAILY)
    args = p.parse_args(argv)
    try:
        path = args.json
        if re.match(r"https?://", path):
            fd, tmp = tempfile.mkstemp(suffix=".json")
            with os.fdopen(fd, "w", encoding="utf-8") as f:
                f.write(fetch(path))
            path = tmp
        _, doc_text = pn.load(path)
        readme = readme_lags(fetch(args.readme), doc_text)
        daily = daily_lags(fetch(args.daily), doc_text)
    except pn.Refused as e:
        print(f"unreadable: {e}")
        return 1
    if readme:
        print(f"README lags the site ({describe(readme)}): the Profile Numbers workflow brings it on its next run; daily.dev follows the README after that")
        return 2
    if daily:
        print(f"README is current, daily.dev lags ({describe(daily)}): sync daily.dev from the README")
        return 2
    print(f"current: README and daily.dev carry {doc_text['programs']} titles, {doc_text['articles_word']} articles, {doc_text['pulls']} pulls")
    return 0


if __name__ == "__main__":
    sys.exit(main())
