import json
from pathlib import Path
import unittest

import recommend as model


class TestAnalysis(unittest.TestCase):
    def setUp(self):
        self.sample = json.loads(Path(__file__).with_name('example.json').read_text(encoding="utf-8"))

    def test_exclude_seen(self):
        r=model.analyze(self.sample)
        for u,items in r["recommendations"].items():
            self.assertFalse(set(items)&set(self.sample["history"][u][:-1]))

    def test_cold_start(self):
        self.assertEqual(model.rank({"a":["x"],"b":["y"]},"a",2),[])

    def test_tie_break(self):
        self.assertEqual(model.rank({"a":["x"],"b":["x","c","b"]},"a",2),["b","c"])


if __name__ == "__main__":
    unittest.main()
