"""What must hold for the numbers in this profile (see profile_numbers.py).

Run: python3 -m unittest discover -s scripts
"""

import io
import json
import os
import re
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout

sys.path.insert(0, os.path.dirname(__file__))
import profile_numbers as pn  # noqa: E402

REPO = os.path.join(os.path.dirname(__file__), "..")


def site_json(pulls=1_900_000, articles=9, programs=11):
    doc = {
        "docker_hub_pulls": {"as_of": "2026-12-09", "floor": pulls, "seen": pulls + 35_183, "source": "x"},
        "docker_blog_articles": {"as_of": "2026-12-09", "count": articles, "source": "x"},
        "vendor_programs": {"as_of": "2026-12-09", "count": programs, "source": "x"},
    }
    doc["text"] = pn.render_text(doc)
    return doc


def write(doc):
    f = tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8")
    json.dump(doc, f)
    f.close()
    return f.name


def text_of(doc):
    path = write(doc)
    try:
        return pn.load(path)[1]
    finally:
        os.unlink(path)


README = (
    "# Name\n\n"
    "11<!--pn:programs--> vendor community titles, each awarded by [the vendor](https://example.com).\n\n"
    "- **Docker Official Blog:** nine<!--pn:articles_word--> articles, the latest [A post](https://example.com/a)\n"
    "- **Open source:** [70+ blueprints](https://example.com) · [1.9M+<!--pn:pulls--> Docker Hub pulls (aws-kubectl)](https://example.com/h), the default image\n"
    "\nNothing else here says 11 or nine or 1.9M+.\n"
)


class Words(unittest.TestCase):
    # The same vectors as scripts/profile-numbers.test.mjs on the site.
    def test_words_and_labels_match_the_site(self):
        self.assertEqual([pn.number_word(n) for n in (9, 11, 21, 100)], ["nine", "eleven", "twenty-one", "100"])
        self.assertEqual(
            [pn.pulls_label(n) for n in (1_900_000, 2_000_000, 2_100_000)], ["1.9M+", "2M+", "2.1M+"]
        )
        with self.assertRaises(pn.Refused):
            pn.pulls_label(1_950_000)
        self.assertEqual(pn.WORDS["nine"], 9)
        self.assertEqual(pn.WORDS["twenty-one"], 21)


class SiteFile(unittest.TestCase):
    def test_the_site_file_is_whole_or_refused(self):
        self.assertEqual(text_of(site_json())["pulls"], "1.9M+")
        bad = site_json()
        bad["text"]["pulls"] = "2.5M+"
        with self.assertRaises(pn.Refused):
            text_of(bad)
        for broken in ({}, [], {"docker_hub_pulls": {}}, {**site_json(), "vendor_programs": {"count": "11"}}):
            with self.assertRaises(pn.Refused):
                text_of(broken)

    def test_a_page_that_is_not_json_is_refused(self):
        f = tempfile.NamedTemporaryFile("w", suffix=".json", delete=False)
        f.write("<html>404 Not Found</html>")
        f.close()
        try:
            with self.assertRaises(pn.Refused):
                pn.load(f.name)
        finally:
            os.unlink(f.name)


class Readme(unittest.TestCase):
    def test_a_quiet_day_changes_nothing(self):
        new, changes = pn.update_readme(README, text_of(site_json()))
        self.assertEqual(new, README)
        self.assertEqual(changes, [])

    def test_only_the_numbers_move(self):
        new, changes = pn.update_readme(README, text_of(site_json(pulls=2_000_000, articles=10, programs=12)))
        self.assertEqual(
            sorted(changes),
            [("articles_word", "nine", "ten"), ("programs", "11", "12"), ("pulls", "1.9M+", "2M+")],
        )
        # Take the three numbers out of both texts: what is left is identical.
        scrub = lambda s: re.sub(r"(\d+(?:\.\d)?M\+|\d+|[a-z]+)(?=<!--pn:)", "N", s)
        self.assertEqual(scrub(new), scrub(README))
        # Prose that merely says the same figures, with no marker, is not a number to keep.
        self.assertIn("says 11 or nine or 1.9M+.", new)
        self.assertIn("[2M+<!--pn:pulls--> Docker Hub pulls", new)
        self.assertIn("ten<!--pn:articles_word--> articles", new)
        self.assertIn("12<!--pn:programs--> vendor", new)

    def test_a_number_never_goes_down_here(self):
        with self.assertRaises(pn.Refused):
            pn.update_readme(README, text_of(site_json(pulls=1_800_000)))
        with self.assertRaises(pn.Refused):
            pn.update_readme(README, text_of(site_json(articles=8)))

    def test_the_titles_follow_the_site_down_as_well_as_up(self):
        new, changes = pn.update_readme(README, text_of(site_json(programs=10)))
        self.assertEqual(changes, [("programs", "11", "10")])
        self.assertIn("10<!--pn:programs--> vendor", new)

    def test_a_marker_with_no_number_before_it_is_refused(self):
        with self.assertRaises(pn.Refused):
            pn.update_readme(README.replace("11<!--pn:programs-->", "<!--pn:programs-->"), text_of(site_json()))
        with self.assertRaises(pn.Refused):
            pn.update_readme(README.replace("nine<!--", "some<!--"), text_of(site_json()))

    def test_an_unknown_marker_is_refused(self):
        with self.assertRaises(pn.Refused):
            pn.update_readme(README + "5<!--pn:views-->\n", text_of(site_json()))

    def test_a_lost_marker_is_loud(self):
        with self.assertRaises(pn.Refused):
            pn.update_readme(README.replace("<!--pn:pulls-->", ""), text_of(site_json()))

    def test_line_endings_and_everything_else_survive(self):
        crlf = README.replace("\n", "\r\n")
        new, _ = pn.update_readme(crlf, text_of(site_json(articles=10)))
        self.assertEqual(new, crlf.replace("nine<!--", "ten<!--"))

    def test_the_real_readme_keeps_its_three_markers_each_after_a_number(self):
        # Whatever the numbers are today: a README edit that loses a marker, or
        # puts text between a number and its marker, fails here, in the pull request.
        with open(os.path.join(REPO, "README.md"), encoding="utf-8", newline="") as f:
            real = f.read()
        keys = [m.group(1) for m in pn.MARKER.finditer(real)]
        self.assertEqual(set(pn.REQUIRED) - set(keys), set())
        for m in pn.MARKER.finditer(real):
            self.assertRegex(real[: m.start()], rf"(?<![\w.]){pn.TOKEN[m.group(1)]}$", m.group(0))


class Description(unittest.TestCase):
    DESC = "Senior DevOps Engineer · Docker Captain · 11 vendor programs · 9 Docker Official Blog articles · 1.9M+ Docker Hub pulls (aws-kubectl)"

    def test_only_the_numbers_move(self):
        new = pn.update_description(self.DESC, text_of(site_json(pulls=2_100_000, articles=10, programs=12)))
        self.assertEqual(
            new,
            "Senior DevOps Engineer · Docker Captain · 12 vendor programs · 10 Docker Official Blog articles · 2.1M+ Docker Hub pulls (aws-kubectl)",
        )

    def test_a_quiet_day_changes_nothing(self):
        self.assertEqual(pn.update_description(self.DESC, text_of(site_json())), self.DESC)

    def test_never_lower_and_never_guess(self):
        with self.assertRaises(pn.Refused):
            pn.update_description(self.DESC, text_of(site_json(pulls=1_800_000)))
        with self.assertRaises(pn.Refused):
            pn.update_description(self.DESC, text_of(site_json(articles=8)))
        # A description that was reworded has no place for a number: edit by hand.
        with self.assertRaises(pn.Refused):
            pn.update_description("Senior DevOps Engineer, many programs", text_of(site_json()))


class Cli(unittest.TestCase):
    def test_a_refusal_exits_1_and_leaves_the_readme_as_it_was(self):
        d = tempfile.mkdtemp()
        readme = os.path.join(d, "README.md")
        with open(readme, "w", encoding="utf-8", newline="") as f:
            f.write(README)
        low = write(site_json(pulls=1_800_000))
        err = io.StringIO()
        with redirect_stderr(err), redirect_stdout(io.StringIO()):
            code = pn.main(["readme", "--json", low, readme])
        self.assertEqual(code, 1)
        with open(readme, encoding="utf-8", newline="") as f:
            self.assertEqual(f.read(), README)
        self.assertIn("only goes up", err.getvalue())

    def test_a_site_that_is_down_is_a_refusal_too(self):
        d = tempfile.mkdtemp()
        readme = os.path.join(d, "README.md")
        with open(readme, "w", encoding="utf-8", newline="") as f:
            f.write(README)
        with redirect_stderr(io.StringIO()), redirect_stdout(io.StringIO()):
            code = pn.main(["readme", "--json", os.path.join(d, "missing.json"), readme])
        self.assertEqual(code, 1)
        with open(readme, encoding="utf-8", newline="") as f:
            self.assertEqual(f.read(), README)

    def test_a_good_run_writes_the_new_numbers(self):
        d = tempfile.mkdtemp()
        readme = os.path.join(d, "README.md")
        with open(readme, "w", encoding="utf-8", newline="") as f:
            f.write(README)
        up = write(site_json(articles=10))
        with redirect_stdout(io.StringIO()) as out:
            code = pn.main(["readme", "--json", up, readme])
        self.assertEqual(code, 0)
        self.assertIn("articles_word: nine -> ten", out.getvalue())
        with open(readme, encoding="utf-8", newline="") as f:
            self.assertIn("ten<!--pn:articles_word--> articles", f.read())


if __name__ == "__main__":
    unittest.main()
