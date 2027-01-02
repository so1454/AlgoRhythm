# SWEA 4192. 수영대회
# 정용철 · 4주차 필수 2 · 2026-12-26 · 예제 통과
# 너비 우선 탐색으로 최단 시간을 구한다. 시간과 공간 복잡도는 O(N²).

from collections import deque

dr = (1, -1, 0, 0)
dc = (0, 0, 1, -1)
T = int(input())

for test_case in range(1, T + 1):
    N = int(input())
    a = [list(map(int, input().split())) for _ in range(N)]
    A, B = map(int, input().split())
    C, D = map(int, input().split())

    q = deque()
    # 큐에 넣는 순간 방문 표시해 같은 칸을 중복 탐색하지 않는다.
    q.append((A, B, 0))
    a[A][B] = 1
    # 도착할 수 없으면 -1을 출력한다.
    result = -1
    while q:
        r, c, tmp = q.popleft()
        if (r, c) == (C, D):
            result = tmp
            break
        for d in range(4):
            nr = dr[d] + r
            nc = dc[d] + c
            if 0 <= nr < N and 0 <= nc < N:
                if a[nr][nc] == 0:
                    a[nr][nc] = 1
                    q.append((nr, nc, tmp + 1))

    print(f"#{test_case} {result}")
