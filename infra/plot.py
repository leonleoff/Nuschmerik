from abc import ABC, abstractmethod
from collections.abc import Callable
from typing import Union

import matplotlib.pyplot as plt
import numpy as np
from scipy import integrate


class Plottable(ABC):
    @abstractmethod
    def get_x(self) -> np.ndarray: ...

    @abstractmethod
    def get_y(self) -> np.ndarray: ...

    @abstractmethod
    def get_name(self) -> str: ...

    @abstractmethod
    def get_area(self) -> float: ...

    @abstractmethod
    def get_color(self) -> str: ...


def plot(plottables: list[Plottable]):
    # Initialwerte für globalen Bereich
    x_min, x_max = np.inf, -np.inf
    y_min, y_max = np.inf, -np.inf

    for p in plottables:
        x = p.get_x()
        y = p.get_y()

        # Globale min/max updaten
        local_x_min, local_x_max = np.min(x), np.max(x)
        local_y_min, local_y_max = np.min(y), np.max(y)

        x_min = min(x_min, local_x_min)
        x_max = max(x_max, local_x_max)
        y_min = min(y_min, local_y_min)
        y_max = max(y_max, local_y_max)

        # Einzelnes Objekt zeichnen
        plt.plot(x, y, label=p.get_name(), color=p.get_color())

    # Hilfslinien für Achsen
    plt.axhline(0, color="black", lw=0.8)
    plt.axvline(0, color="black", lw=0.8)

    # Achsenlimits setzen
    plt.xlim(x_min, x_max)
    if np.isfinite(y_min) and np.isfinite(y_max) and y_min != y_max:
        pad = 0.05 * (y_max - y_min)
        plt.ylim(y_min - pad, y_max + pad)

    plt.legend()
    plt.show()
