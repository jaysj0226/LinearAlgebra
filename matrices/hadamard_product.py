# 아다마르 곱
import numpy as np

A = np.random.randn(4, 3)
B = np.random.randn(4, 3)

print(A * B)
print(np.multiply(A, B))
print(A @ B.T)  # 행렬곱

if np.array_equal(A * B, np.multiply(A, B)):
    print('아다마르 곱 두 형식은 동일하다.')
else:
    print('두 결과가 다르다.')
