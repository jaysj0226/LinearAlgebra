"""
영공간이란 Ay = 0을 만족하는 모든 벡터 y의 집합.

아래 A에서 [1, 1], [-1, -1]뿐만 아니라 [0.775767, 0.775767]도
식을 만족한다. 이렇게 두 성분이 같은 벡터를 모으면
N(A) = {t[1, 1] | t ∈ ℝ}이 된다.

B는 영벡터만 식을 만족한다. N(B) = {0}이라 기저 벡터가 없다.
"""

import numpy as np
from scipy.linalg import null_space

A = np.array([[1, -1], [-2, 2]])
B = np.array([[1, -1], [-2, 3]])

print('N(A)의 기저')
print(null_space(A))
print('N(B)의 기저')
print(null_space(B))
