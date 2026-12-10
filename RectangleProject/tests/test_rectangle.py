import sys
import os
import unittest

sys.path.insert(0, os.path.abspath(
    os.path.join(os.path.dirname(__file__), '..', 'src')
))

from rectangle import calculate_area, calculate_perimeter


class TestRectangle(unittest.TestCase):
    """Тесты функций вычисления площади и периметра."""

    def test_calculate_area(self):
        """Проверяет вычисление площади: 5 * 3 = 15."""
        self.assertEqual(calculate_area(5, 3), 15)

    def test_calculate_perimeter(self):
        """Проверяет вычисление периметра: 2 * (5 + 3) = 16."""
        self.assertEqual(calculate_perimeter(5, 3), 16)

    def test_zero_dimensions(self):
        """Проверяет корректность вычислений при нулевом размере."""
        self.assertEqual(calculate_area(5, 0), 0)
        self.assertEqual(calculate_perimeter(5, 0), 10)

    def test_negative_dimensions(self):
        """Проверяет обработку отрицательных размеров."""
        with self.assertRaises(ValueError):
            calculate_area(-5, 3)

        with self.assertRaises(ValueError):
            calculate_perimeter(5, -3)