import unittest
from agents.rawloop.sandbox.mathutils import average

class TestAverage(unittest.TestCase):
    def test_average(self):
        self.assertAlmostEqual(average([2, 4, 6]), 4.0)