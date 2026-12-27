import unittest
from scraper import find_events
from apply_all import checklist


class Archive(unittest.TestCase):
    def test_filter(self):
        item = {"name":"Test Meetup","link":"https://example.org/event"}
        rows = [item, item, dict(item,link="file:///test")]
        self.assertEqual(list(find_events(" MEET ", rows)), [("Test Meetup", item["link"])])
        self.assertEqual(list(find_events("missing", rows)), [])

    def test_examples(self):
        self.assertTrue(list(find_events()))
        self.assertNotEqual(checklist("Devfolio"), checklist("Google Forms"))

    def test_terms_and_invalid_links(self):
        rows = [None, {}, {"name": "Meet Up", "link": "https://["},
                {"name": "Meet Up", "link": "https://example.org:invalid"},
                {"name": "Meet Up", "link": "https://example.org"}]
        self.assertEqual(list(find_events(" UP  meet ", rows)), [("Meet Up", "https://example.org")])
