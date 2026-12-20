import unittest

from aims.dvd import DigitalVideoDisc
from aims.search import search_by_category


class TestSearchCategory(unittest.TestCase):
    def test_search_by_category_matches_case_insensitive(self):
        items = [
            DigitalVideoDisc("The Lion King", "Animation", cost=19.95),
            DigitalVideoDisc("Star Wars", "Science Fiction", cost=24.95),
            DigitalVideoDisc("Aladdin", "Animation", cost=18.99),
        ]
        result = search_by_category(items, "animation")
        self.assertEqual([d.title for d in result], ["The Lion King", "Aladdin"])

    def test_search_by_category_no_match(self):
        items = [DigitalVideoDisc("The Lion King", "Animation", cost=19.95)]
        self.assertEqual(search_by_category(items, "Horror"), [])


if __name__ == "__main__":
    unittest.main()
