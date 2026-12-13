import unittest
from citefmt import format_citation

class TestCiteFmt(unittest.TestCase):
    def test_styles(self):
        entry = {"author": "Kim, J.", "year": "2026", "title": "Offline Study", "venue": "J. EdTech"}
        self.assertEqual(format_citation(entry, "APA"), "Kim, J. (2026). Offline Study. J. EdTech.")
        self.assertEqual(format_citation(entry, "MLA"), 'Kim, J.. "Offline Study." J. EdTech, 2026.')
        self.assertEqual(format_citation(entry, "IEEE"), 'Kim, J., "Offline Study," J. EdTech, 2026.')

if __name__ == "__main__":
    unittest.main()
