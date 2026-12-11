import unittest
from demo import analyze


class AnalyzeTest(unittest.TestCase):
    def test_rate_and_reset(self):
        first, second = analyze({"samples":[[0,10],[2,16],[4,2]],"max_gap_seconds":5})
        self.assertEqual(first["rate"],3)
        self.assertEqual((second["increase_lower_bound"],second["rate"]),(2,None))

    def test_gap(self):
        self.assertTrue(analyze({"samples":[[0,0],[20,3]],"max_gap_seconds":10})[0]["gap"])

    def test_duplicate_timestamp(self):
        with self.assertRaises(ValueError):
            analyze({"samples":[[0,0],[0,1]],"max_gap_seconds":10})
