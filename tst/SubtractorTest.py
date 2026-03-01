import unittest
from src.Subtractor import Subtractor

class SubtractorTest(unittest.TestCase):
    def test_subtract(self):
        a = subtract()
        self.assertEqual(a.subtract(5, 3), 2)
        self.assertEqual(a.subtract(5, 5), 0)
        self.assertEqual(a.subtract(2, 0), 2)

if __name__ == "__main__":
    unittest.main()
