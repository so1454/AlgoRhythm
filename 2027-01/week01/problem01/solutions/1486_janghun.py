import sys
sys.stdin = open("input.txt", "r")
T = int(input())

# 여러개의 테스트 케이스가 주어지므로, 각각을 처리합니다.
for test_case in range(1, T + 1):

    # 부분집합을 사용해서 풀어봄
    # 근데 부분집합코드 기억안나서 전에꺼 찾아서 그거 보면서 풀었음
    def dfs(idx, total):
        # 담아서 내보내줄 변수 값 글로벌로 받음
        global min_height
        
        # 함수 탈출문(가지치기함)
        # 현재까지 쌓은 탑의 높이가 선반의 높이 이상이라면
        if total >= B:
            # 기존 최소 높이보다 작다면 갱신
            if total < min_height:
                # 담아주고 리턴(재귀)
                min_height = total
            return

        # 인덱스가 +1 씩 되니까 N명이랑 같아지면 종료
        if idx == N:
            return

        # 이게 부분집합 코드,,
        # 인덱스는 다음사람으로, total에는 현재 키를 넣어줌
        # 현재의 점원을 선택 O
        dfs(idx + 1, total + height[idx])

        # 인덱스는 다음사람으로 하되, total에 현재 키는 안넣어줌
        # 현재의 점원을 선택 X
        dfs(idx + 1, total)


    # -------------------------함수 종료 끝
    # 서점인원 N, 높이 B
    N, B = map(int, input().split())
    # 점원들의 키
    height = list(map(int, input().split()))

    # 점원들의 키보다 가장가장 큰 수(초기값)
    min_height = 10000000000000000

    # 인덱스/합 0,0으로 초기 보내줌
    dfs(0, 0)

    # 가장 높은 탑 - B(높이가 제일 큰 선반)
    result = min_height - B
    print(f'#{test_case} {result}')