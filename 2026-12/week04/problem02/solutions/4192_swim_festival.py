import sys
sys.stdin = open("sample_input.txt", "r")

T = int(input())
# 여러개의 테스트 케이스가 주어지므로, 각각을 처리합니다.
for test_case in range(1, T + 1):
    
    N = int(input())
    swim_shape = [list(map(int, input().split())) for _ in range(N)]
    start_A, start_B = list(map(int, input().split()))
    end_C, end_D = list(map(int, input().split()))
    
    # 4방향 나 기준 위아래왼오
    di = [-1,1, 0, 0]
    dj = [0,0,-1, 1]
    
    # 도착 전까지 cnt해줌
    cnt = 0
    
    # 방문기록
    visited = [[0]*N for _ in range(N)]
    
    # 시작 위치는 이미 방문한곳으로 1로 넣고 시작
    visited[start_A][start_B] = 1
    
    # 처음에 시작위치를 넣고 시작하려면?
    # 어떻게 하죵..?
    # 아니 내 위치를 어떻게 잡지
    # 내 위치를 계속 바꿔주는거임 for문으로 일단 들어가서
    my_position = [(start_A, start_B)]

    
    # 이제 최적을 찾을때까지 계속 while을 돌리되,
    while True :
        # 끝을 만나면 끝내줄꺼임 
        if visited[end_C][end_D] == 1 :
            break

        # 내 위치에 암것도 안들어가 있다. =
        # 더이상 이동할 곳이 없다면 -1을 넣어줄것임
        if not my_position:
            cnt = -1
            break
            
        # 위치를 저장해서 내 위치에 담아줄 틀
        position = []

        # 내 위치 i,j 에 담아줌 굿굿..
        for i, j in my_position:
            
            # 이제 4방향 순회
            for d in range(4) :
                ni = i + di[d]
                nj = j + dj[d]
                
                if 0 <= ni < N and 0 <= nj < N  :
                    if swim_shape[ni][nj] == 0 and visited[ni][nj] == 0:
                        # 방문 기록
                        visited[ni][nj] = 1
                        
                        # 여기로 왔으니까 여기로 이동
                        # 여기를 시작으로 다시 지정 해줄라고 담음
                        position.append((ni,nj))
        # 온곳을 세어줌
        cnt += 1
        # 내 위치 바꿔줌 다음위치로
        my_position = position        


    print(f'#{test_case} {cnt}')