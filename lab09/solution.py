import numpy as np


def make_hours():
    return np.arange(0,22,3)

def vector_report(values):
    return values[2], values[-1], values[2:7], values[::2], values[::-1]

def change_vector(values):
    matrix = values.copy()
    matrix[1:4] = 99
    matrix[::2] = -1