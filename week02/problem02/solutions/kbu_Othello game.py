T = int(input())
for tc in range(1, T + 1):
    N, M = map(int, input().split())
    board = [[0] * N for _ in range(N)]
    dx = [-1, -1, -1, 0, 0, 1, 1, 1]
    dy = [-1, 0, 1, -1, 1, -1, 0, 1]

    #정중앙 돌 배치
    m = N // 2
    board[m-1][m-1] = board[m][m] = 2   # 백: 좌상, 우하
    board[m-1][m] = board[m][m-1] = 1   # 흑: 우상, 좌하

    # 상대방 돌을 돌리기 위해서 해야할거...    
    # 델타 돌리기
    # 전부 다 놓고 나서 보드를 전체 탐색 해서 흑 백 상태 확인해야할듯(for 문으로?)

    for _ in range(M):
        x, y, c = map(int, input().split())
        x -= 1
        y -= 1  
        board[x][y] = c                      

        # 놓은 돌을 기준으로 8방향을 하나씩 확인
        for d in range(8):
            flip_list = []                        # 이 방향에서 뒤집힐 후보 좌표

            # 놓은 돌에서 k칸 떨어진 곳을 차례로 확인
            # (보드 크기가 N이라 한 방향으로 최대 N-1칸까지만 갈 수 있다)
            for k in range(1, N):
                nx = x + dx[d] * k
                ny = y + dy[d] * k

                # 보드 밖이면 뒤집지 않고 이 방향은 끝
                if not (0 <= nx < N and 0 <= ny < N):
                    break
                # 빈칸이면 뒤집지 않고 이 방향은 끝
                if board[nx][ny] == 0:
                    break
                # 상대 돌이면 후보에 담고 다음 칸으로
                if board[nx][ny] != c:
                    flip_list.append((nx, ny))
                # 내 돌이면 지금까지 담은 후보를 전부 뒤집기
                else:
                    for fx, fy in flip_list:
                        board[fx][fy] = c
                    break

    # 흑 백 갯수 세기
    black = 0
    white = 0
    for i in range(N):
        for j in range(N):
            if board[i][j] == 1:
                black += 1
            elif board[i][j] == 2:
                white += 1
    print(f"#{tc} {black} {white}")
