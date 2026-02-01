from .rectangle import Rectangle
import math

class Square(Rectangle):
    """Represents a square """
    def __init__(self, color, side):
        if side <= 0:
            raise ValueError("Side must be greater than 0")
        super().__init__(color, side, side)

        @property
        def side(self):
            """Side length of the square."""
            return self.width

    def __str__(self):
        return f"Square (Color: {self.color}, Side: {self.width})"