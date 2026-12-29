import unittest
from check import missing


class Check(unittest.TestCase):
    def test_gap(self):
        self.assertEqual(missing(dict(expected=["project"], present=[])), ["project"])

    def test_ok(self):
        self.assertEqual(missing(dict(expected=["folder"], present=["folder"])), [])

    def test_invalid(self):
        with self.assertRaises(ValueError):
            missing(dict(expected=["bad"], present=[]))
