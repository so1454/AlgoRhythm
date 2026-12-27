'''
[문제] SWEA 1954.달팽이 숫자 
달팽이: 1 ~ N*N 숫자, 시계 방향 
입력받은 정수 N 크기의 달팽이를 출력하라 
달팽이 크기 N은 1 <= N <= 10 

ex) N = 3 
1 2 3 
8 9 4
7 6 5

[문제 접근방식]
-nx, ny로 우측으로 한 칸 씩 이동하면서, 현재 값에서 1씩 더하고
-N*N범위를 벗어나기 전에, 우측으로 90도 회전해서 전진하면 되겠다 
-값이 N*N값을 벗어난다면 중지하면 되겠다. 

'''

T = int(input())
for tc in range(1, T+1):
    N = int(input())

    # 1. 숫자 적을 배열 생성
    grid = [[0] * N for _ in range(N)]

    # 2. 한칸씩 이동하도록 델타 접근
    #     동 남 서 북
    dx = [0, 1, 0, -1]  # 행
    dy = [1, 0, -1, 0]  # 열

    # 3. 초기값 설정 
    x = 0
    y = 0
    dir = 0 #동쪽(우측)으로 움직이니깐 

    # 범위 검사 함수 (인덱스가 N*N을 벗어나지 않는지)
    def in_range(x, y):
        return 0 <= x < N and 0 <= y < N 

    # 4. 우측으로 한칸씩 이동하며 숫자 키우기 
    for num in range(1, N*N+1): 
        grid[x][y] = num # 현재 위치에 숫자 기록 

        # 이동할 위치 nx, ny 
        nx = x + dx[dir]
        ny = y + dy[dir] 

        # 범위 검사 (#이동할 위치가 범위 벗어난다면)
        # 이동하다가 이미 숫자 적힌거 마주치면 거기서도 회전
        if not in_range(nx, ny) or grid[nx][ny] != 0 : 
            #우측으로 90도 회전 
            dir = (dir+1) % 4  
            #변한 위치로 다시 이동 위치 계산
            nx = x + dx[dir]
            ny = y + dy[dir]

        # 이동할 위치 실제 반영
        x = nx
        y = ny            
                
    
    print(f'#{tc}')
    for row in grid: 
        print(*row)  #출력 : * (리스트 값 꺼내기) 