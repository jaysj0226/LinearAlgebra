import matplotlib.pyplot as plt
import numpy as np

sizes = np.arange(3, 31)
iterations = 100
det_matrix = np.zeros((len(sizes), iterations))

for i, n in enumerate(sizes):
    for j in range(iterations):
        S = np.random.randn(n, n)
        S[:, 0] = S[:, 1]
        det_matrix[i, j] = np.abs(np.linalg.det(S))

# 두 열이 같으니 행렬식은 0이다. 계산할 때 얼마나 오차가 생길까?
# 평균이 정확히 0인 경우에는 로그를 취할 수 없어 비워 둔다.
mean_abs_det = np.mean(det_matrix, axis=1)
log_mean = np.ma.log(mean_abs_det)

plt.figure(figsize=(6, 4))
plt.plot(sizes**2, log_mean, 'ks-', linewidth=3)
plt.xlabel('Number of elements in the matrix')
plt.ylabel('Log of mean absolute determinant')
plt.title('Empirical determinants of singular matrices')
plt.tight_layout()
plt.savefig('singular_determinants.png', dpi=300)
plt.show()
