import math
from .shape import Shape


class Circle(Shape):
    """ Represents a circle. """

    def __init__(self, color, radius):
        super().__init__(color)

        if radius <= 0:
            raise ValueError("Circle radius must be positive")
        self._radius = radius

    @property
    def radius(self):
        """Radius of the circle."""
        return self._radius

    def get_area(self):
        return math.pi * self._radius ** 2

    def get_perimeter(self):
        return 2 * math.pi * self._radius

    def __str__(self):
        return f"Circle ({self.color}) | R: {self.radius}"




