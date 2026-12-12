import numpy as np


def make_hours():
    return np.arange(0,22,3)

def vector_report(vector):
    return vector[2], vector[-1], vector[2:7], vector[::2], vector[::-1]