from abc import ABC, abstractmethod
from typing import Callable

import numpy as np
import sympy as sp
from IPython.display import display

# def do_dum_gaus(matrix: np.ndarray,loglevel:int =2):
#    if matrix.ndim != 2:
#        raise ValueError("swap_rows expects a 2D array.")
#
#    for j in range(1,len(matrix[0])):
#        elimateRow: MatrixOperation = elimateRow(j)
#        apply_modification(matrix,elimateRow,"nametodo")
#
# def elimateRow(int j)
#    def _modifier
#        for i in range(j+1,len(matrix)+1):
