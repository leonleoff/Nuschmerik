from abc import ABC, abstractmethod
from collections.abc import Callable
from typing import Callable, Union

import matplotlib.pyplot as plt
import numpy as np
import sympy as sp
from IPython.display import display
from scipy import integrate

from infra.plot import Plottable


class Matrix_Modification(ABC):
    def __init__(self, name: str, description: str, log_level: int) -> None:
        self.name = name
        self.description = description
        self.log_level = log_level

    @abstractmethod
    def get_modification(self) -> Callable[[np.ndarray], np.ndarray]: ...


class Swap_Rows(Matrix_Modification):
    def __init__(self, j: int, i: int, log_level: int) -> None:
        self.j = int(j)
        self.i = int(i)
        super().__init__(
            name=f"Swap {j},{i}",
            description=f"This function will swap row {j} and {i}",
            log_level=log_level,
        )

    def get_modification(self) -> Callable[[np.ndarray], np.ndarray]:
        i, j = self.i, self.j

        def _modifier(matrix: np.ndarray) -> np.ndarray:
            if matrix.ndim != 2:
                raise ValueError("swap_rows expects a 2D array.")
            if min(i, j) < 0 or max(i, j) >= matrix.shape[0]:
                raise IndexError("row index out of bounds")
            m = matrix.copy()
            m[[i, j]] = m[[j, i]]  # swap rows
            return m

        return _modifier


def apply_modification(
    matrix: np.ndarray,
    modification: Matrix_Modification,
) -> np.ndarray:
    """Apply a Matrix_Modification, show before/after using SymPy pretty display."""
    if modification.log_level > 0:
        print("-------")
        print(f"-Start: {modification.name}")
        print(modification.description)
        print("Before:")
        display(sp.Matrix(matrix))

    try:
        changed = modification.get_modification()(matrix)
    except Exception as e:
        print(f"⚠️ Error: {e}")
        raise

    if modification.log_level > 0:
        print("After:")
        display(sp.Matrix(changed))
        print(f"-Finished: {modification.name}")
        print("-------")

    return changed
