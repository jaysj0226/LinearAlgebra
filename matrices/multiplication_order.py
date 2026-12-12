# 표준 행렬 곱셈
# 표준을 붙인 까닭은 아다마르 곱, 스칼라 곱셈과 구분 짓기 위함이다.
import numpy as np

A = np.random.randn(4, 4)
B = np.random.randn(4, 4)

AB = A @ B
BA = B @ A
print(AB)
print(BA)

if np.allclose(AB, BA):
    print('True')
else:
    print('False, 정방행렬이라 한들 곱하는 순서를 바꾸면 값이 다를 수 있다.')
    print(AB.shape)
    print(BA.shape)
