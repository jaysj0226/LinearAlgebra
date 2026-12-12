import matplotlib.pyplot as plt
import numpy as np


# M, r을 토대로 M×M 정방행렬 만들기
def make_matrix(M, r):
    return np.random.randn(M, r) @ np.random.randn(r, M)


# 행렬 크기는 20×20이고, 랭크의 범위는 2부터 15까지
mat_size = 20
ranks = range(2, 16)
results = np.zeros((len(ranks), len(ranks), 2), dtype=int)

for i, rank_a in enumerate(ranks):
    for j, rank_b in enumerate(ranks):
        A = make_matrix(mat_size, rank_a)
        B = make_matrix(mat_size, rank_b)
        results[j, i, 0] = np.linalg.matrix_rank(A + B)
        results[j, i, 1] = np.linalg.matrix_rank(A @ B)

# 두 그림에서 같은 색은 같은 랭크를 가리키도록 한다.
fig, axs = plt.subplots(1, 2, figsize=(10, 6))
limits = (ranks[0] - 0.5, ranks[-1] + 0.5)
for i, title in enumerate(['Rank of A + B', 'Rank of AB']):
    h = axs[i].imshow(
        results[:, :, i], vmin=0, vmax=mat_size, origin='lower',
        extent=(*limits, *limits),
    )
    fig.colorbar(h, ax=axs[i], fraction=0.045)
    axs[i].set_title(title)
    axs[i].set_xlabel('Rank of A')
    axs[i].set_ylabel('Rank of B')

fig.tight_layout()
fig.savefig('rank_of_sum_and_product.png', dpi=300)
plt.show()
