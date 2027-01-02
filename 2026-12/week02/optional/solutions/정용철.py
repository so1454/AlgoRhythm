T = int(input())

for test_case in range(1, T + 1):
    # 가로와 세로에서 찾은 자리를 같은 result에 합산합니다.
    result = 0
    N,K=map(int,input().split())
    a=[list(map(int,input().split()))for _ in range(N)]
    # 가로와 세로 모두 연속된 1의 길이를 세면 되므로, 열도 행처럼 읽을 수 있게
    # 전치 배열을 만듭니다. 원본 열 i를 위에서 아래로 모아 a_trans[i]에 넣습니다.
    # a_trans[i][j]는 원본의 a[j][i]라서 같은 반복문에서 세로도 확인할 수 있습니다.
    a_trans=[]
    for i in range(N):
        tmp=[]
        for j in range(N):
            tmp.append(a[j][i])
        a_trans.append(tmp)
    # i번째 가로줄은 cnt, i번째 세로줄은 cnt_trans로 따로 셉니다.
    # 줄이 바뀔 때 두 값을 0으로 시작해 이전 줄의 길이가 섞이지 않게 합니다.
    for i in range(N):
        cnt=0
        cnt_trans=0
        for j in range(N):
            # 1을 만나면 현재 흰 칸 구간이 이어집니다. 길이가 K에 도달해도
            # 다음 칸이 1이면 더 길어지므로, 0을 만나 구간이 끝났을 때 셉니다.
            # 예를 들어 K가 3이고 1 1 1 1 0이면 끝에서 길이가 4라 세지 않습니다.
            if a[i][j]==1:
                cnt+=1
            else:
                if cnt==K:
                    result+=1
                # 막힌 칸 뒤에서 새 구간을 셀 수 있도록 길이를 초기화합니다.
                cnt=0
            # 전치 배열에서도 같은 조건으로 구간을 끝내고, 세로 길이만 초기화합니다.
            if a_trans[i][j]==1:
                cnt_trans+=1
            else:
                if cnt_trans==K:
                    result+=1
                cnt_trans=0

        # 격자의 경계도 0을 만난 것처럼 구간을 끝냅니다. 마지막 칸이 1이면
        # 반복문 안에서 세지 못하므로 가로·세로에 남은 길이를 한 번씩 확인합니다.
        # 예를 들어 K가 3이고 줄이 0 0 1 1 1로 끝나면 여기서 1자리를 더합니다.
        if cnt==K:
            result+=1
        if cnt_trans==K:
            result+=1

    print(f"#{test_case} {result}")
