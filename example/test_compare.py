import json
import unittest
from pathlib import Path

from compare import Catalog, compare, rupees


class FixtureTests(unittest.TestCase):
    def test_snapshot(self):
        expected = Path(__file__).with_name("expected.json")
        self.assertEqual(compare(), json.loads(expected.read_text(encoding="utf8")))

    def test_missing_warranty_and_known_zero(self):
        elm, arc = compare()
        self.assertIsNone(elm["warranty"])
        self.assertEqual(elm["delivery"], 0)
        self.assertEqual(arc["warranty"], "1 year")

    def test_shipping_flips_order(self):
        elm, arc = compare()
        self.assertLess(arc["price"], elm["price"])
        self.assertEqual(arc["total"] - elm["total"], 150)

    def test_model_identity(self):
        self.assertEqual(compare("BM21"), [])
        self.assertEqual({x["raw_code"] for x in compare()}, {"BM 20", "BM-20"})

    def test_invalid_inputs(self):
        for value in ["", "free?", "4,9", "5.99"]:
            with self.assertRaises(ValueError):
                rupees(value)
        with self.assertRaises(ValueError):
            Catalog().feed('<a class="product" href="../other.html">')


if __name__ == "__main__":
    unittest.main()
