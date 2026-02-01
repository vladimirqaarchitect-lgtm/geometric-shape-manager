from .shape import Shape
import math

class Ellipse(Shape):
    """ Represents an ellipse """

    def __init__(self, color, a, b):
        super().__init__(color)

        if a<=0 or b<=0:
            raise ValueError("Axes must be positive")

        self._a = a # semi-major axis
        self._b = b # semi-minor axis

    @property
    def a(self):
        return self._a

    @property
    def b(self):
        return self._b

    def get_area(self):
        return math.pi * self._a * self._b

    def get_perimeter(self):
        # Ramanujan approximation (1st)
        # P ≈ π [ 3(a+b) - sqrt((3a+b)(a+3b)) ]

        return math.pi * (3 * (self._a + self._b) - math.sqrt((3 * self._a + self._b) * (self._a + 3 * self._b)))

    def __str__(self):
        return f"Ellipse (Color:{self.color} | a:{self._a} | b:{self.b})"