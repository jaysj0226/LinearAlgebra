# 분배법칙 확인
import numpy as np


def add_first(s, A, B):
    return s * (A + B)


def multiply_first(s, A, B):
    return s * A + s * B


def multiply_right(s, A, B):
    return A * s + B * s


s = np.random.randn()
N = np.random.randn(3, 4)
M = np.random.randn(3, 4)
first = add_first(s, N, M)
second = multiply_first(s, N, M)
third = multiply_right(s, N, M)
print(first)
print(second)
print(third)
print(np.allclose(first, second) and np.allclose(first, third))
