import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import matplotlib.pyplot as plt
import numpy as np
import circuit_calculation as cc

a = np.array([[2,1],[1,-1]])
b = np.array([7,2])
# print(len(a))

print(cc.lin_solver(a,b))
