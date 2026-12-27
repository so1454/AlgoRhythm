                                         
T = int(input())
# 여러개의 테스트 케이스가 주어지므로, 각각을 처리합니다.
for test_case in range(1, T + 1):
    N, M = list(map(int, input().split()))
    ground = [list(map(int, input().split())) for _ in range(N)]
   
    candidate = 0
    check_can = 0
     
    di = [-1, -1, -1, 0, 0, 1, 1, 1]
    dj = [-1, 0, 1, -1, 1, -1, 0, 1]
 
    for i in range(N) :
        for j in range(M) :
            check_can = ground[i][j]
            cnt = 0
             
            for d in range(8) :
                ni = i + di[d]
                nj = j + dj[d]
                 
                if 0 <= ni < N and 0 <= nj < M:
                    if check_can > ground[ni][nj]:
                        cnt += 1
                 
            if cnt >= 4 :
                candidate += 1
                 
     
    print(f'#{test_case} {candidate}')
 