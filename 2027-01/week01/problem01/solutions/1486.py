T = int(input())

for tc in range(1, T+1):
    # 점원의 수 N, 선반의 높이 B
    N,B = map(int, input().split())
    # 점원들 키 입력 H
    H = list(map(int, input().split()))
    S = sum(H)

    # 부분집합 배열 초기화

    arr = [0]

    # 가능한 모든 높이 생성
    # 모든 점원의 키의 합 18, 목표 선반 높이 16
    for h in H:
        for i in range(len(arr)):
            arr.append(arr[i] + h)  # [0,1,3,4,3,4,6,7,5,6,8,9,8,9,11,12,6,7,9,10,9,10,12,13,11,12,14,15,14,15,17,18]
            # 총 2^5개의 부분집합, 32개 생성
    # 결과 초기화
    result = S - B

    # 선반 높이 이상인 경우 최솟값 갱신
    for num in arr:
        if num >= B:
            if num-B < result:
                # 결과 갱신
                result = num-B

    # 결과 출력
    print(f'#{tc} {result}')
