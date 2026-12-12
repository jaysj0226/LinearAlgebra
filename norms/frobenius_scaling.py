import matplotlib.pyplot as plt
import numpy as np

num_of_experiments = 10
scaling_vals = np.linspace(0, 50, 40)
# 스칼라 값 40개, 각 10번씩 실험할 40×10 영행렬
matrix_norms = np.zeros((len(scaling_vals), num_of_experiments))
for i, s in enumerate(scaling_vals):
    for j in range(num_of_experiments):
        R = np.random.randn(10, 10) * s
        matrix_norms[i, j] = np.linalg.norm(R, 'fro')

plt.plot(scaling_vals, np.mean(matrix_norms, axis=1), 'ko-')
plt.xlabel('Scalar')
plt.ylabel('Mean Frobenius norm')
plt.show()

print(matrix_norms[0:1])
