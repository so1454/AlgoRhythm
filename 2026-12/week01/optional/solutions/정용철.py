from collections import deque

T = int(input())

dr = (1, -1, 0, 0)
dc = (0, 0, 1, -1)

for test_case in range(1, T + 1):
    N = int(input())
    a = [list(map(int, input().strip())) for _ in range(N)]
    # 게이트에 닿는 경로가 없으면 0을 그대로 출력합니다.
    result = 0

    # 거리 0인 출발점과 구분하기 위해 아직 방문하지 않은 칸은 -1로 둡니다.
    visited = [[-1] * N for _ in range(N)]

    for i in range(N):
        for j in range(N):
            if a[i][j] == 2:
                sr = i
                sc = j

    # 한 번 이동할 때마다 거리가 1씩 늘어나므로 가까운 칸부터 확인하는 BFS를 사용합니다.
    q = deque()
    q.append((sr, sc))
    visited[sr][sc] = 0

    while q:
        cr, cc = q.popleft()

        if a[cr][cc] == 3:
            # 처음 꺼낸 게이트의 거리가 최소 이동 횟수입니다.
            # 이동 횟수는 도착 칸까지 센 값이므로 1을 빼면 중간 칸 수가 됩니다.
            result = visited[cr][cc] - 1
            break

        for d in range(4):
            ddr = cr + dr[d]
            ddc = cc + dc[d]

            if 0 <= ddr < N and 0 <= ddc < N:
                if a[ddr][ddc] != 1 and visited[ddr][ddc] == -1:
                    # 큐에 넣기 전에 거리를 기록해 같은 칸이 여러 번 들어가는 것을 막습니다.
                    visited[ddr][ddc] = visited[cr][cc] + 1
                    q.append((ddr, ddc))

    print(f"#{test_case} {result}")
