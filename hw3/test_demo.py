import unittest
import demo

class TestDemo(unittest.TestCase):
    def test_add(self):
        self.assertEqual(demo.add(1, 2), 3)
        self.assertEqual(demo.add(-1, 1), 0)

    def test_divide(self):
        self.assertEqual(demo.divide(4, 2), 2.0)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            demo.divide(1, 0)

if __name__ == "__main__":
    unittest.main(verbosity=2)
