
import sys
sys.stdin = open("input.txt", "r")

T = int(input())
# 여러개의 테스트 케이스가 주어지므로, 각각을 처리합니다.
for test_case in range(1, T + 1):
    puzzle = [list(map(int, input().split())) for _ in range(9)]

    # 결과 값을 1로 둠 => 겹친 경우에 0으로 만들어 줄 것임
    result = 1
    
    # 가로
    # 0,1 / 0,2 / 0,3 (행 고정 열만 올라감)
    # i가 고정 올라가는 값이 j
    for i in range(9):
        # 방문 기록을 남길 temp_arr_row 배열을 행마다 새로 생성
        # 스도쿠 1-9임. 9칸 필요
        temp_arr_row = [0]*9
        for j in range(9) :
            # 방문기록을 남김 '값 - 1 = 인덱스' => 인덱스의 값에 +1 해줌
            temp_arr_row[puzzle[i][j]-1] += 1
        
        # i 행 temp_arr_row에 담긴 값을 확인
        for a in range(9) :
            # 각 배열의 값 중에 1보다 크면 무조건 겹친 것이므로, 결과에 0담고 break
            if temp_arr_row[a] > 1  :
                result = 0 
                break

    # 세로
    '''
    1,0
    2,0
    3,0
    (열 고정 행만 올라감)
    '''
    
    for i in range(9):
        # 방문 기록을 남길 temp_arr_col 배열을 열마다 새로 생성
        # 스도쿠 1-9임. 9칸 필요
        temp_arr_col = [0]*9
        
        for j in range(9) :
            # 방문기록을 남김 '값 - 1 = 인덱스' => 인덱스의 값에 +1 해줌
            temp_arr_col[puzzle[j][i]-1] +=1
        
        # 방문기록 배열에 담긴 값 확인
        for a in range(9) :
            # 1번보다 많이 방문했으면 겹친 것임
            if temp_arr_col[a] > 1 :
                result = 0 
                break
    
    # 용철쓰 찬스 1-9까지 3 건너 뛰어서 중간 값을 찾아줌
    for i in range(1, 9, 3):
        for j in range(1,9,3) :
            
            # 방문기록을 남길 배열 생성
            temp_arr_round = [0]*9
            
            # 그냥 정사각형 한바퀴를 다 돌아버림 (본인 포함해서 총 9개)
            for m,n in [(1,0),(1,1),(-1,-1),(-1,0),(0,1),(0,-1),(-1,1),(1,-1),(0,0)] :
                temp_m = i + m
                temp_n = j + n 
                
                # 배열 인덱스 범위 안에 있는 것만 해줄꺼임 (이거 안해주면 out of range 오류 발생)
                if 0 <= temp_m < 9 and 0 <= temp_n < 9 :
                    # 방문기록을 남김 '값 - 1 = 인덱스' => 인덱스의 값에 +1 해줌
                    temp_arr_round[puzzle[temp_m][temp_n]-1] += 1
            
            # 한바퀴 돌고, 방문기록 확인
            for a in range(9) :
                # 방문을 1보다 더 많이 했네? => 겹친다!
                if temp_arr_round[a] > 1  :
                    result = 0
                    break
            
    print(f'#{test_case} {result}')

            
