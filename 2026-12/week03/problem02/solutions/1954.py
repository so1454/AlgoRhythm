import sys
from pathlib import Path

sys.stdin = open(Path(__file__).with_name("input.txt"), "r", encoding="utf-8")

T = int(input())

for test_case in range(1, T + 1):
    N = int(input())

    a = [[0] * N for _ in range(N)]

    di = [0, 1, 0, -1]
    dj = [1, 0, -1, 0]

    i = 0
    j = 0
    d = 0

    for num in range(1, N * N + 1):
        a[i][j] = num

        ni = i + di[d]
        nj = j + dj[d]

        if ni < 0 or ni >= N or nj < 0 or nj >= N or a[ni][nj] != 0:
            d = (d + 1) % 4

            ni = i + di[d]
            nj = j + dj[d]

        i = ni
        j = nj

    print(f"#{test_case}")

    for row in a:
        print(*row)