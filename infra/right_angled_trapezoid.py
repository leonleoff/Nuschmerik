from collections.abc import Callable
from typing import Tuple, Union

import matplotlib.pyplot as plt
import numpy as np
from scipy import integrate

from infra.plot import Plottable


class RightAngledTrapezoid(Plottable):
    def __init__(self, left: Tuple[float, float], right: Tuple[float, float]) -> None:
        # The trapezoid is defined by only two top points (left, right).
        # The bottom points are always projected vertically onto the x-axis.
        self.left = left
        self.right = right

    def get_x(self) -> np.ndarray:
        return np.array(
            [self.left[0], self.left[0], self.right[0], self.right[0], self.left[0]]
        )

    def get_y(self) -> np.ndarray:
        return np.array([0, self.left[1], self.right[1], 0, 0])

    def get_name(self) -> str:
        return ""

    def get_color(self):
        return "blue"

    def get_area(self) -> float:
        base = abs(self.right[0] - self.left[0])
        return base * (self.left[1] + self.right[1]) / 2
