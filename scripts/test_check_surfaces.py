"""What the surfaces check must say (see check_surfaces.py).

Run: python3 -m unittest discover -s scripts
"""

import io
import json
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stdout

sys.path.insert(0, os.path.dirname(__file__))
import check_surfaces as cs  # noqa: E402
import profile_numbers as pn  # noqa: E402
from test_profile_numbers import README, site_json, text_of  # noqa: E402


def daily_page(titles="11", articles="nine", pulls="1.9M+"):
    html = (
        "<p>"
        f"{titles} vendor community titles, each awarded by the vendor's own program. "
        '<a href="https://example.com">One of fewer than 250</a>.</p>'
        f"<ul><li><strong>Docker Official Blog:</strong> {articles} articles, the latest <a href=\"x\">A post</a></li>"
        f'<li><a href="https://example.com">{pulls} Docker Hub pulls (aws-kubectl)</a>, the default image</li></ul>'
    )
    data = {"props": {"pageProps": {"user": {"readmeHtml": html}}}}
    return f'<html><script id="__NEXT_DATA__" type="application/json">{json.dumps(data)}</script></html>'


class Readme(unittest.TestCase):
    def test_current_and_lagging(self):
        self.assertEqual(cs.readme_lags(README, text_of(site_json())), [])
        lags = cs.readme_lags(README, text_of(site_json(pulls=2_000_000, articles=10)))
        self.assertEqual(sorted(lags), [("articles_word", "nine", "ten"), ("pulls", "1.9M+", "2M+")])

    def test_a_readme_without_its_markers_is_unreadable_not_current(self):
        with self.assertRaises(pn.Refused):
            cs.readme_lags("# Name\n\nNothing here.\n", text_of(site_json()))


class DailyDev(unittest.TestCase):
    def test_current(self):
        self.assertEqual(cs.daily_lags(daily_page(), text_of(site_json())), [])

    def test_each_number_that_lags_is_named(self):
        lags = cs.daily_lags(daily_page(), text_of(site_json(pulls=2_000_000, articles=10, programs=12)))
        self.assertEqual(
            sorted(lags),
            [("articles", "nine", "ten"), ("programs", "11", "12"), ("pulls", "1.9M+", "2M+")],
        )

    def test_a_page_that_changed_shape_is_unreadable_not_current(self):
        for page in ("<html>Just a moment...</html>", daily_page().replace("vendor community titles", "titles")):
            with self.assertRaises(pn.Refused):
                cs.daily_lags(page, text_of(site_json()))
        with self.assertRaises(pn.Refused):
            cs.about_text('<script id="__NEXT_DATA__">{"props": {}}</script>')


class Main(unittest.TestCase):
    def files(self, doc, readme, page):
        d = tempfile.mkdtemp()
        out = []
        for name, content in (("site.json", json.dumps(doc)), ("README.md", readme), ("page.html", page)):
            path = os.path.join(d, name)
            with open(path, "w", encoding="utf-8") as f:
                f.write(content)
            out.append(path)
        return ["--json", out[0], "--readme", out[1], "--daily", out[2]]

    def run_main(self, *files):
        out = io.StringIO()
        with redirect_stdout(out):
            code = cs.main(self.files(*files))
        return code, out.getvalue()

    def test_all_current(self):
        code, line = self.run_main(site_json(), README, daily_page())
        self.assertEqual(code, 0)
        self.assertIn("current", line)

    def test_readme_lags_first_because_daily_dev_follows_it(self):
        code, line = self.run_main(site_json(articles=10), README, daily_page())
        self.assertEqual(code, 2)
        self.assertTrue(line.startswith("README lags"), line)

    def test_daily_dev_lags_when_the_readme_is_current(self):
        newer = README.replace("nine<!--", "ten<!--")
        code, line = self.run_main(site_json(articles=10), newer, daily_page())
        self.assertEqual(code, 2)
        self.assertTrue(line.startswith("README is current, daily.dev lags"), line)

    def test_an_unreadable_page_is_exit_1(self):
        code, line = self.run_main(site_json(), README, "<html>blocked</html>")
        self.assertEqual(code, 1)
        self.assertIn("unreadable", line)


if __name__ == "__main__":
    unittest.main()
