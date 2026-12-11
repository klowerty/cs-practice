import numpy as np
from numpy import dtypes
from numpy.ma.core import shape, ndim, size
from numpy.matlib import identity

hours = np.arange(0, 22, 3)
line = np.linspace(0,1,5)
zeros = np.zeros(6, dtype=int)
unknown_table = np.full((2,3), -1)
identity = np.ones((3,3))
print(hours, shape(hours), ndim(hours),  size(hours), hours.dtype)
print(hours[2])
print(hours[-1])
print(hours[2:6])
print(hours[::2])
print(hours[::-1])