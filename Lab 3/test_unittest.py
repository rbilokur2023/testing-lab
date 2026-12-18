import unittest

from app import Figure


class TestFigure(unittest.TestCase):
    def test_square_angles(self):
        self.assertEqual(Figure("квадрат", 5).get_angles, [90, 90, 90, 90])

    def test_rectangle_angles(self):
        self.assertEqual(Figure("прямокутник", 5).get_angles, [90, 90, 90, 90])

    def test_triangle_angles(self):
        self.assertEqual(Figure("трикутник", 5).get_angles, [60, 60, 60])

    def test_invalid_type(self):
        with self.assertRaises(ValueError):
            Figure("коло", 5)


if __name__ == "__main__":
    unittest.main()
