'''
[문제] SWEA 4192.수영대회 (완전탐색)
N * N 크기의 수영장
-언제든 이동 할 수 있는 곳: 0
-장애물이 있는 곳 : 1

가장 빠른길로 가면, 몇초안에 골인할 수 있는가?(출발지점에서 도착지점까지)

'''
T = int(input())
for tc in range(1, T+1):
    N = int(input()) # 수영장 크기 N
    pool = [ list(map(int, input().split())) for _ in range(N) ] #수영장

    A, B = map(int, input().split()) # 시작위치 A, B 
    C, D = map(int, input().split()) # 도착위치 C, D 

    # 이동할 위치 델타 탐색 
    #    북 동 남 서
    dx = [-1,0,1,0] # 행
    dy = [0,1,0,-1] # 열

    # 범위 벗어나지 않는 검사 함수 
    def in_range(x, y):
        return 0 <= x < N and 0 <= y < N 

    # 방문 여부 기록할 배열 
    visited = [[0] * N for _ in range(N)]

    # 출발 위치(시작 위치)
    visited[A][B] = 1 #시작위치 A,B에 미리 방문 기록 
    current_position = [(A, B)] # time초일때, 내가 서있을 수 있는 칸들의 모음: current_position
    # ex. 0초일 때 : [(0,0)]
    # ex. 1초 지나면:[(1,0),(0,1)] -> 1초 지나서 아래/오른쪽으로 한칸씩 갈 수 있음
    # ex. 2초 지나면:[(2,0),(1,1),(0,2)] -> (1,0)에서 한칸 더 간 곳들과, (0,1)에서 한칸 더 간 곳들 모두 모아둠


    #시간 세는 변수
    time = 0

    #이동하며 탐색하기 
    #도착위치에 도달할때까지 
    while current_position : # 갈수 있는 좌표가 남아있는 동안 반복  
        # 종료 조건
        if (C,D) in current_position: #종료위치 C,D에 도달하면
            break   # 멈추기

        next_positions = []  #다음 1초 뒤 이동할 수 있는 좌표 담을 리스트

        for x, y in current_position: #하나씩 꺼내 상하좌우 확인
            #방향 이동하며 탐색하기 
            for dir in range(4):
                nx = x + dx[dir]
                ny = y + dy[dir]  

            # 범위 이내이고, 방문처리 안 되어 있고, 장애물이 아닌 길이면,
            if in_range(nx,ny) and visited[nx][ny] == 0 and pool[nx][ny] == 0 : 
                visited[nx][ny] = 1 # 방문 처리 
                next_positions.append((nx,ny)) #다음 1초 뒤 위치 목록 추가 

        current_position = next_positions #1초 흘렀으니 현재 위치 = 다음 위치 반영
        time += 1 # 1초 증가 

    print(f'#{tc} {time}')