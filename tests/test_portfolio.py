from html.parser import HTMLParser
from pathlib import Path
import unittest

DOCS = Path(__file__).resolve().parents[1] / "docs"

class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = []
        self.links = []
        self.images = []
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.append(a["id"])
        if tag == "a" and "href" in a:
            self.links.append(a["href"])
        if tag == "img":
            self.images.append(a)

class PortfolioTests(unittest.TestCase):
    def test_navigation(self):
        page = Page(DOCS / "index.html")
        self.assertEqual(len(page.ids), len(set(page.ids)))
        for href in page.links:
            if href.startswith("#"):
                self.assertIn(href[1:], page.ids)
            elif href == "cv.html":
                self.assertTrue((DOCS / href).is_file())
        self.assertIn("https://www.linkedin.com/in/eddy-santana-5419a4422", page.links)

    def test_image_alternatives(self):
        for img in Page(DOCS / "index.html").images:
            self.assertIn("alt", img)

    def test_palette(self):
        html = (DOCS / "index.html").read_text(encoding="utf-8")
        for color in ("#F8F7F4", "#1A1A1A", "#E4E2DE", "#A38D68"):
            self.assertIn(color, html)

if __name__ == "__main__":
    unittest.main()
