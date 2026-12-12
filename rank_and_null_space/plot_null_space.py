import matplotlib.pyplot as plt
import numpy as np
from scipy.linalg import null_space

xlim = [-3, 3]
A = np.array([[1, -1], [-2, 2]])
color = [[0, 0, 0], [0.7, 0.7, 0.7]]

# plot()은 아직 잘 모르는 게 있는 것 같다.
# https://laboputer.github.io/machine-learning/2020/05/04/matplitlib-tutorial/
# 여기서 좀 더 공부해야겠다.
# plt.plot(x 범위, y 범위)
# 아래 for문은 plt.plot([0, A[0, 0]], [0, A[0, 1]])
#             plt.plot([0, A[1, 0]], [0, A[1, 1]])
for i, row in enumerate(A):
    plt.plot([0, row[0]], [0, row[1]], color=color[i], label=str(row.tolist()))

# 영공간의 기저 벡터
null_vec = null_space(A)[:, 0]
plt.plot([0, null_vec[0]], [0, null_vec[1]], 'r-', label='y')

# 영공간의 나머지 벡터들도 같은 직선 위에 있다.
t = np.array(xlim) / null_vec[0]
plt.plot(t * null_vec[0], t * null_vec[1], 'g:', label='N(A)')
plt.title('Rows of A and the null space')

plt.xlim(xlim)
plt.ylim(xlim)
plt.gca().set_aspect('equal')
plt.legend()
plt.grid()
plt.show()
