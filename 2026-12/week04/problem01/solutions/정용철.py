# SWEA 10760. 우주선착륙2
# 정용철 · 4주차 필수 1 · 2026-12-26 · 예제 통과
# 8방향 델타 탐색으로 착륙 후보를 찾는다. 시간과 공간 복잡도는 O(NM).

T = int(input())
dr = (-1, -1, -1, 0, 0, 1, 1, 1)
dc = (-1, 0, 1, -1, 1, -1, 0, 1)

for test_case in range(1, T + 1):
    N, M = map(int, input().split())
    a = [list(map(int, input().split())) for _ in range(N)]

    result = 0
    for r in range(N):
        for c in range(M):
            # 현재 칸보다 낮은 이웃만 센다.
            cnt = 0
            for d in range(8):
                nr = dr[d] + r
                nc = dc[d] + c
                if 0 <= nr < N and 0 <= nc < M:
                    if a[r][c] > a[nr][nc]:
                        cnt += 1
            if cnt >= 4:
                result += 1

    print(f"#{test_case} {result}")
