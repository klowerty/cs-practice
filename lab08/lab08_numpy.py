import numpy as np
from numpy import dtypes
from numpy.ma.core import shape, ndim, size, transpose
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

temperatures = np.array([
    [12, 14, 13, 15],
    [11, 13, 16, 17],
    [10, 12, 15, 18],
])
print(temperatures.shape, temperatures.ndim, temperatures.size)
print(temperatures[1][2])
print(temperatures[0])
print(temperatures[:, -1])
print(temperatures[:2, 1:])
print(temperatures[:2, 1:3])

matrix = np.arange(1, 26).reshape(5, 5)

print(matrix[:3], matrix[:3].shape)
print(matrix[-2:], matrix[-2:].shape)
print(matrix[:, :2], matrix[:, :2].shape)
print(matrix[1:4, 2:5], matrix[1:4, 2:5].shape)


changed_hours = hours.copy()

changed_hours[2:5] = 99
changed_hours[1::2] = -1
print(changed_hours, hours)
# без .copy() - это была бы ссылка на тот же объект:
# changed_hours = hours обе переменные указывают на один список в памяти

changed_matrix = matrix.copy()
changed_matrix[1] = 0
changed_matrix[:,-1] = -1
changed_matrix[:,-2] = 0
changed_matrix[1:4, 1:4] = 100
print(changed_matrix)
print(matrix)

numbers = np.arange(12)
table = numbers.reshape(3,4)
transposed = table.T
print(numbers.shape)
print(table.shape)
print(transposed.shape)
# reshape(3, 4) работает, потому что 3 * 4 = 12 - столько же элементов,
# сколько в numbers (np.arange(12)). reshape(5, 3) вызовет ошибку,
# потому что 5 * 3 = 15 ≠ 12: reshape не может создать 15 ячеек из 12 элементов.