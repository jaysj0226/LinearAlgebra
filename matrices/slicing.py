import matplotlib.pyplot as plt
import numpy as np

C = np.arange(100).reshape(10, 10)
C_1 = C[0:5, 0:5]

# 원래 행렬과 왼쪽 위 5×5 부분을 같은 색 범위로 그리기
fig, axs = plt.subplots(1, 2, figsize=(10, 5))
for ax, matrix in zip(axs, (C, C_1)):
    ax.imshow(matrix, cmap='gray', origin='upper', vmin=0, vmax=C.max())
    for (j, i), num in np.ndenumerate(matrix):
        color = 'white' if num < 50 else 'black'
        ax.text(i, j, num, color=color, ha='center', va='center')

axs[0].plot([4.5, 4.5], [-0.5, 9.5], 'w--')
axs[0].plot([-0.5, 9.5], [4.5, 4.5], 'w--')
axs[0].set_title('Original matrix')
axs[1].set_title('Submatrix')

fig.tight_layout()
fig.savefig('slicing.png', dpi=300)
plt.show()
