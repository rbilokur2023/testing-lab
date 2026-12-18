import unittest
from unittest.mock import patch

from app import (Figure, count_symbols, count_vowels, create_name,
                 check_number, divide, input_square)


class TestFunctions(unittest.TestCase):
    def test_count_symbols(self):
        self.assertEqual(3, count_symbols("abc"))
        self.assertEqual(0, count_symbols(""))

    def test_vowels_english(self):
        self.assertEqual(3, count_vowels("unit test"))

    def test_vowels_uppercase(self):
        self.assertEqual(5, count_vowels("AEIOU"))

    def test_vowels_no_vowels(self):
        self.assertEqual(0, count_vowels("rhythm"))

    def test_vowels_empty(self):
        self.assertEqual(0, count_vowels(""))

    def test_vowels_digits(self):
        self.assertEqual(0, count_vowels("12345"))

    def test_vowels_ukrainian(self):
        self.assertEqual(4, count_vowels("Україна"))

    def test_create_name(self):
        self.assertEqual("Роман", create_name("Роман"))
        with self.assertRaises(ValueError):
            create_name("")

    def test_check_number(self):
        self.assertEqual(5, check_number(5))
        with self.assertRaises(AssertionError):
            check_number(-1)

    def test_divide_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            divide(1, 0)

    @patch("builtins.input", return_value="5")
    def test_input_square(self, mock_input):
        self.assertEqual(25, input_square())
        mock_input.assert_called_once()


class TestFigure(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.types = ["квадрат", "прямокутник", "трикутник"]

    def setUp(self):
        self.square = Figure("квадрат", 5)

    def tearDown(self):
        self.square = None

    @classmethod
    def tearDownClass(cls):
        cls.types = None

    def test_figure_type(self):
        self.assertEqual("квадрат", self.square.get_figure_type)

    def test_figure_length(self):
        self.assertEqual(5, self.square.get_figure_length)

    def test_figure_lengths(self):
        for figure_type in self.types:
            for length in [1, 5, 10]:
                with self.subTest(figure_type=figure_type, length=length):
                    figure = Figure(figure_type, length)
                    self.assertEqual(length, figure.get_figure_length)

    def test_angles_square(self):
        self.assertEqual([90] * 4, self.square.get_angles())

    def test_angles_rectangle(self):
        self.assertEqual([90] * 4, Figure("прямокутник", 4).get_angles())

    def test_angles_triangle(self):
        self.assertEqual([60] * 3, Figure("трикутник", 3).get_angles())

    def test_zero_length(self):
        with self.assertRaises(ValueError):
            Figure("квадрат", 0)

    def test_negative_length(self):
        with self.assertRaises(ValueError):
            Figure("квадрат", -5)

    def test_unknown_type(self):
        with self.assertRaises(ValueError):
            Figure("коло", 5)


if __name__ == "__main__":
    unittest.main()
