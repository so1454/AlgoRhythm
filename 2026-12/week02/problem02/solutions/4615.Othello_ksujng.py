'''
[문제] 4615. 재미있는 오셀로 게임 
흑 백 / 번갈아가며 놓아 보드에 많은 사람 승리하는 게임
4x4, 6x6, 8x8 보드 
정가운데에 아래와 같이 두고 시작 (B:흑/ W:백)
W B
B w 
그 후 흑B, 백W 번갈아가며 돌 놓음 
내가 놓을 돌과 내 돌 사이에(가로/세로/대각선) 상대의 돌이 있을때만 놓을 수 있음 
-> 놓으면 상대 돌이 내 돌로 바뀜 
돌 놓을 곳 없으면 상대 플레이어가 다시 돌 놓음
보드 빈 곳 없거나 / 양 플레이어 모두 놓을 곳 없으면 게임 끝
=> 그때 보드에 있는 돌 개수 많은 플레이어가 승리 
'''

T = int(input())

for tc in range(1, T+1):
    N, M = map(int, input().split())  #N: 보드 한변 길이 / M: 플레이어가 돌 놓는 횟수 
    # N:4, M:12 
    board = [ [0] * N for _ in range(N)]  #보드판 형성하기 

    # 2. 8방향 (북,남,서,동, 북서,북동,남서,남동)
    dx = [-1, 1, 0, 0, -1, -1, 1, 1]
    dy = [0, 0, -1, 1, -1, 1, -1, 1]

    # 0. 정중앙에 돌 4개 두기 
    # 정가운데에 아래와 같이 두고 시작 (B:흑/ W:백)
    # W B
    # B w 
    mid = N // 2 # 정중앙 위치 
    board[mid][mid] = board[mid-1][mid-1] = 2 # 2: 백 
    board[mid][mid-1] = board[mid-1][mid] = 1 # 1: 흑 
    #이거 어떻게 하지???? -> 
    # **주의점: 짝수 (4, 6, 8) 니까 (//2) 몫 2,3,4 위치가 W(백)임
    # **주의점: 2,3,4 위치는 인덱스로 1,2,3에 위치함 -> [mid-1]이 W위치임 
    # **주의점: 맨 윗줄 왼쪽 W를 [mid-1]기준으로 두고, 나머지 인덱스 계산


    # 1. M줄 동안 놓인 돌 위치, 돌 색 가져오기 
    for _ in range(M):
        x, y, color = map(int, input().split()) 
        # 행, 열, 색깔 -> 1, 2, 1 -> (1,2)에 1(흑돌)놓기 
        
        #**인덱스 1 씩 빼는거 빠짐(인덱스는 0부터 시작하지만, 1부터 보드는 시작하니깐) -> 보완
        x -= 1
        y -= 1
        board[x][y] = color  # 색깔 지정 


        # 3. 방향 이동하며 놓을곳 탐색 
        for dir in range(8):
            nx = x + dx[dir]  # 이동할 위치 nx, ny 
            ny = y + dy[dir]

            flip_list = [] # 상대팀 돌 만나면 뒤집을 위치 저장 
            # [ (1, 2), (0, 1)]

            # 보드 밖 넘어가진 않는지 검사하는 함수 
            def in_range(x, y):
                return 0 <= x < N and 0 <= y < N

            # 이동할 nx, ny위치가 범위를 벗어나지 않는다면, 
            while in_range(nx, ny):  ## **if문이 아닌 while로 해야지 끝까지 전진하며 검사 
                if board[nx][ny] == 0:  # 이동 위치에 입력이 없으면(0이면)
                    break   # 중지하고 다음 위치 탐색 

                elif board[nx][ny] != color: # 이동 위치가 상대팀 돌이면 (색이 다르면)
                    flip_list.append((nx, ny))  # 내 돌로 바꿀 리스트에 넣고 
                    nx += dx[dir]   # 그 주변 추가 탐색 
                    ny += dy[dir]

                else:  # 이동 위치가 내 돌이면(색이 같으면)
                    for fx, fy in flip_list:  # 모아둔 상대 돌 리스트 뒤집기 
                        board[fx][fy] = color

                    break  # 뒤집은 후에는 중지 

# 아아아시간부족.......... -> 흑돌, 백돌 개수 출력하기 
    black = 0 
    white = 0
    for i in range(N):
        for j in range(N):
            if board[i][j] == 1: #값이 1이면, 
                black += 1  #블랙에 1 추가 
            elif board[i][j] == 2 : #값이 2면,
                white += 1  #흰색에 1 추가 

    print(f'#{tc} {black} {white}')