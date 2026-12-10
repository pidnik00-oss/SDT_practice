def calculate_area(width, height):
    """
    Вычисляет площадь прямоугольника.

    Пример вызова: calculate_area(5, 3) -> 15
    """
    if width < 0 or height < 0:
        raise ValueError("Dimensions cannot be negative")

    return width * height


def calculate_perimeter(width, height):
    """
    Вычисляет периметр прямоугольника.

    Пример вызова: calculate_perimeter(5, 3) -> 16
    """
    if width < 0 or height < 0:
        raise ValueError("Dimensions cannot be negative")

    return 2 * (width + height)