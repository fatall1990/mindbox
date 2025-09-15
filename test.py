import unittest
import math
import area_calculation


class TestAreaCircle(unittest.TestCase):
    """Тесты для функции area_circle"""

    def test_area_circle_positive_radius(self):
        """Тест площади круга с положительным радиусом"""
        result = area_calculation.area_circle(5)
        expected = f"Площадь круга:{math.pi * 25:.2f}"
        self.assertEqual(result, expected)

    def test_area_circle_radius_1(self):
        """Тест площади круга с радиусом 1"""
        result = area_calculation.area_circle(1)
        expected = f"Площадь круга:{math.pi:.2f}"
        self.assertEqual(result, expected)

    def test_area_circle_negative_radius(self):
        """Тест площади круга с отрицательным радиусом"""
        result = area_calculation.area_circle(-5)
        self.assertEqual(result, "Некорректный радиус")

    def test_area_circle_zero_radius(self):
        """Тест площади круга с нулевым радиусом"""
        result = area_calculation.area_circle(0)
        self.assertEqual(result, "Некорректный радиус")


class TestAreaTriangle(unittest.TestCase):
    """Тесты для функции area_triangle"""

    def test_area_triangle_3_4_5(self):
        """Тест площади треугольника 3-4-5"""
        result = area_calculation.area_triangle(3, 4, 5)
        s = 6.0
        expected = f"Площадь треугольника:{s:.2f}"
        self.assertEqual(result, expected)

    def test_area_triangle_equilateral(self):
        """Тест площади равностороннего треугольника"""
        result = area_calculation.area_triangle(5, 5, 5)
        s = math.sqrt(7.5 * (7.5 - 5) * (7.5 - 5) * (7.5 - 5))  # Формула Герона
        expected = f"Площадь треугольника:{s:.2f}"
        self.assertEqual(result, expected)

    def test_area_triangle_negative_side(self):
        """Тест площади треугольника с отрицательной стороной"""
        result = area_calculation.area_triangle(-3, 4, 5)
        self.assertEqual(result, "Некорректные значения длин")

    def test_area_triangle_zero_side(self):
        """Тест площади треугольника с нулевой стороной"""
        result = area_calculation.area_triangle(0, 4, 5)
        self.assertEqual(result, "Некорректные значения длин")

    def test_area_triangle_invalid_triangle(self):
        """Тест несуществующего треугольника"""
        result = area_calculation.area_triangle(1, 1, 3)
        self.assertEqual(result, "Такого треугольника не существует")


if __name__ == '__main__':
    unittest.main(verbosity=2)