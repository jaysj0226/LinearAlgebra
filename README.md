# 선형대수 연습장

선형대수를 공부하면서 손으로 계산한 식을 NumPy로 확인해 봤다.

행렬에 6을 더하면 어느 원소가 바뀔까? NumPy에서 `A + 6`을 출력해 보니 모든 원소에 6이 더해졌다. 대각 원소만 바꾸려면 단위행렬을 써서 `A + 6 * np.eye(len(A))`로 계산해야 한다. [두 결과를 나란히 출력해 본 코드](matrices/diagonal_shift.py)다.

## 행렬 연산

- [10 × 10 행렬에서 왼쪽 위 5 × 5만 잘라 그리기](matrices/slicing.py)
- [스칼라를 먼저 곱해도 분배법칙이 성립할까?](matrices/distributive_law.py)
- [같은 위치의 원소끼리 곱하는 `*`와 행렬곱 `@`](matrices/hadamard_product.py)
- [정방행렬 두 개를 곱할 때 순서를 바꿔 보기](matrices/multiplication_order.py)

## 프로베니우스 노름

두 행렬의 차를 구하고, 각 원소를 제곱해서 모두 더한 뒤 제곱근을 취하면 두 행렬 사이의 거리를 구할 수 있다.

- [두 행렬에 0.9를 몇 번 곱하면 거리가 1보다 작아질까?](norms/frobenius_distance.py)
- [스칼라의 크기에 따라 노름이 어떻게 달라지는지 그리기](norms/frobenius_scaling.py)

## 행렬식, 랭크, 영공간

[영공간을 구하는 예제](rank_and_null_space/null_space.py)에서는 행렬의 오른쪽 아래 숫자 하나만 바꿨다.

```python
A = np.array([[1, -1], [-2, 2]])
B = np.array([[1, -1], [-2, 3]])
```

`Ax = 0`은 두 성분이 같은 벡터라면 모두 만족한다. 두 번째 행의 2를 3으로 바꾸면 `Bx = 0`을 만족하는 벡터는 영벡터 하나만 남는다. 그래서 `null_space(B)`가 돌려주는 기저 행렬은 열이 0개다.

- [행벡터와 영공간을 같은 좌표평면에 그리기](rank_and_null_space/plot_null_space.py)
- [두 열이 같은 행렬의 행렬식은 컴퓨터에서도 정확히 0일까?](rank_and_null_space/singular_determinants.py)
- [두 행렬의 랭크를 바꿔 가며 합과 곱의 랭크 비교하기](rank_and_null_space/rank_of_sum_and_product.py)

## 실행

저장소 폴더에서 보고 싶은 파일 하나만 실행하면 된다.

```bash
python -m pip install numpy scipy matplotlib
python matrices/diagonal_shift.py
python rank_and_null_space/plot_null_space.py
```

*My Python notes on matrix operations, the Frobenius norm, rank and null spaces.*
