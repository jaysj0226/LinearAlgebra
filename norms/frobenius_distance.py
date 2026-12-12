# 프로베니우스 거리 구하기
import numpy as np


def frobenius(M1, M2):
    D = M1 - M2
    return np.sqrt(np.sum(D**2))


# 난수 행렬 두 개 만들기
N = 10
s = 1
cnt = 0
A = np.random.randn(N, N)
B = np.random.randn(N, N)

# 프로베니우스 거리가 1 이상일 때만 두 행렬에 0.9를 곱한다.
while frobenius(s * A, s * B) >= 1:
    s *= 0.9
    cnt += 1

# 스칼라를 곱한 횟수와 최종 거리 출력
print(f'reps = {cnt}, scalar = {s}')
print(f'final Frobenius distance = {frobenius(s * A, s * B)}')
