import sys

sys.stdin = open("sample_input(1).txt", "r")



T = int(input())
# 여러개의 테스트 케이스가 주어지므로, 각각을 처리합니다.
for test_case in range(1, T + 1):
    N, M = list(map(int, input().split()))
    
    # 돌이 놓일 판을 공백으로 만들어줌
    oselo_arr = [[0]*N for _ in range(N)]
    
    # 원래 자리에 있던 돌 배치
    mid = N // 2
    oselo_arr[mid-1][mid-1] = oselo_arr[mid][mid] = 2
    oselo_arr[mid-1][mid] = oselo_arr[mid][mid-1] = 1

    # 델타탐색
    di = [0, 0, -1, 1, -1, 1, -1, 1] 
    dj = [-1, 1, 0, 0, -1, -1, 1, 1]
    
    # 돌면서 인덱스/색깔 받고 해당 칸에 놓으면서 게임시작
    for _ in range(M) :
        # color는 내 돌!!!!!
        r,c,color = list(map(int, input().split()))
        # 배열에 맞추려면 (idx - 1) 해주기!
        idx_r = r-1
        idx_c = c-1
        not_color = 3-color

        # 내 색 먼저 칠해줌
        oselo_arr[idx_r][idx_c] = color
        
        
        for i in range(8):
            # 내 돌 아닌거 담아줘서 이거 나중에 돌려서 내 돌로 바꿀꺼임
            not_my_stone = []
            
            ni = idx_r + di[i]
            nj = idx_c + dj[i]
            
            while 0<= ni <N and 0 <= nj <N and oselo_arr[ni][nj] == not_color :
                # 내 스톤과 다른 색인 걸 조건으로 넣어줘서
                # while에 들어오면 첨부터 append해줌
                not_my_stone.append((ni, nj))
                
                # 가로 세로 대각선 확인해줄꺼임
                ni += di[i]
                nj += dj[i]

                # 단, 조건이 있음
                if 0<= ni <N and 0 <= nj <N :
                # 해당 칸의 오셀로의 색이 내 색이랑 같은경우 = color
                # 혹은 비어있는 경우 = 0
                # 딱 거기서 끊기고, 내 스톤이 아닌것들 바꿔줄꺼임
                    if oselo_arr[ni][nj] == color :
                        for si, sj in not_my_stone :
                        # 내 색깔로 바꿔줌
                            oselo_arr[si][sj] = color
                        break
                    
                    # 그냥 0 이고, 빈칸이면 멈춰버리기
                    elif oselo_arr[ni][nj] == 0:
                        break
                    
                
    black = 0
    white = 0
    # 색깔세기
    for i in range(N):
        for j in range(N) :
            if oselo_arr[i][j] == 1 :
                black += 1
            elif oselo_arr[i][j] ==2 :
                white += 1
    print(f'#{test_case} {black} {white}')