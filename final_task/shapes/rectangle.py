import math
from .shape import Shape


class Rectangle(Shape):
    """ Represents a rectangle """

    def __init__(self, color, width, height):
        super().__init__(color)
        if width <= 0 or height <= 0:
            raise ValueError("Dimensions must be positive")
        self._height = height
        self._width = width

    @property
    def height(self):
        """Height of the rectangle."""
        return self._height

    @property
    def width(self):
        """Width of the rectangle."""
        return self._width

    def get_area(self):
        return self._height * self._width

    def get_perimeter(self):
        return 2 * (self._width + self._height)

    def __str__(self):
        return f"Rectangle ({self.color}) | {self.width} x {self.height}"
