import math


class Shape:
    """ Base class for all shapes """
    def __init__(self, color):
        self._color = color

    @property
    def color(self):
        return self._color

    def get_area(self):
        return 0.0

    def get_perimeter(self):
        return 0.0

    def __str__(self):
        return f"Shape (Color: {self.color})`"
