import math


def area_circle(radius):
    """Функция расчета площади круга"""
    if radius <= 0:
        return "Некорректный радиус"
    s = math.pi * radius ** 2
    return f"Площадь круга:{s:.2f}"


def area_triangle(a, b, c):
    """Функция расчета площади треугольника"""
    if a <= 0 or b <= 0 or c <= 0:
        return "Некорректные значения длин"
    if a + b <= c or b + c <= a or a + c <= b:
        return "Такого треугольника не существует"
    p = (a + b + c) / 2
    s = math.sqrt(p * (p - a) * (p - b) * (p - c))
    triangle_check(a, b, c)
    return f"Площадь треугольника:{s:.2f}"


def triangle_check(a, b, c):
    """ Поверяем является ли треугольник прямоугольным"""
    sides = sorted([a, b, c])
    if sides[2] ** 2 == sides[0] ** 2 + sides[1] ** 2:
        print("Треугольник прямоугольный")
    else:
        print("Треугольник не является прямоугольным")
