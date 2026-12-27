# 스도쿠 검증하기
# 스도쿠 완성이라면 1
# 스도쿠 실패면 0
T = int(input())
for tc in range(1,T+1):
    arr = [list(map(int, input().split())) for _ in range(9)]
    ans = 1
    # 가로 세로 곂치는 부분 있나 확인하기
    for i in range(9):
        # 가로줄 숫자 몇번 나왔는지 확인하기 위해서 배열
        r_cnt = [0] * 10
        # 세로줄 숫자 몇번 나왔는지 확인하기 위해서 배열
        c_cnt = [0] * 10
        for j in range(9):
            r_cnt[arr[i][j]] += 1
            c_cnt[arr[j][i]] += 1
        for k in range(1,10):
            # 나온 숫자들이 1이 아니라면 ans에 0 출력
            if r_cnt[k] != 1 or c_cnt[k] != 1:
                ans = 0
    # 3X3 곂치는 부분 있는지 확인하기
    for i in range(0,9,3):
        for j in range(0,9,3):
            square_cnt = [0] * 10
            for d in range(3):
                for k in range(3):
                    square_cnt[arr[i+d][j+k]] += 1
            for r in range(1,10):
                if square_cnt[r] != 1:
                    ans = 0
    print(f"#{tc} {ans}")
