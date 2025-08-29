from collections.abc import Callable
from typing import Union

import matplotlib.pyplot as plt
import numpy as np
from scipy import integrate

from infra.plot import Plottable


class Function(Plottable):
    def __init__(
        self,
        min_x: int,
        max_x: int,
        mapping: Callable[[Union[float, np.ndarray]], Union[float, np.ndarray]],
        deg: int,
    ) -> None:
        self.min_x = min_x
        self.max_x = max_x
        self.mapping: Callable[[Union[float, np.ndarray]], Union[float, np.ndarray]] = (
            mapping
        )
        self.deg: int = deg

    def get_x(self) -> np.ndarray:
        return np.linspace(self.min_x, self.max_x, 800)

    def get_y(self) -> np.ndarray:
        return self(self.get_x())

    def __call__(self, x: Union[float, np.ndarray]) -> Union[float, np.ndarray]:
        return self.mapping(x)

    def __repr__(self) -> str:
        return f"Function: Degree={self.deg}, Roots={self.roots}"

    def get_name(self) -> str:
        return f"Poly deg: {self.deg}"

    def get_color(self):
        return "red"

    def get_area(self) -> float:
        result, _ = integrate.quad(lambda t: float(self(t)), self.min_x, self.max_x)
        return result


def generate_random_poly(
    max_deg: int = 4, min_root: int = -10, max_root: int = 10
) -> Function:

    # Zufälligen Grad wählen
    deg = np.random.randint(1, max_deg + 1)

    # Zufällige Nullstellen wählen
    if deg <= 2:
        roots = np.random.randint(min_root + 1, max_root, size=(deg))
    else:
        roots = np.random.randint(min_root + 1, max_root, size=(deg - 2))
        roots = np.append(roots, [min_root, max_root])

    # Polynom definieren
    mapping = lambda x: np.prod([(x - r) for r in roots], axis=0)

    return Function(min_root, max_root, mapping, deg)
