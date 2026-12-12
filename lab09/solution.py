import numpy as np


def make_hours():
    return np.arange(0,22,3)

def vector_report(values):
    return values[2], values[-1], values[2:6].tolist(), values[::2].tolist(), values[::-1].tolist()

def change_vector(values):
    matrix = values.copy()
    matrix[1:4] = 99
    matrix[::2] = -1
    return matrix.tolist()

def cap_above(values, limit):
    mask = values > limit
    matrix = values.copy()
    matrix[mask] = limit
    return matrix.tolist()


def celsius_to_fahrenheit(values):
    return (values * 9 / 5 + 32).tolist()