T = int(input())
for test_case in range(1, T + 1):
    N = int(input())
    # 점수 하나가 한 자리이므로 문자마다 숫자로 바꾸면 첫 점수 0도 집계할 수 있습니다.
    a = list(map(int, input().strip()))
    # 가능한 점수가 0~9뿐이라 길이 10인 리스트에 횟수를 바로 누적합니다.
    tmp = [0] * 10
    for i in range(N):
        # 동점이면 큰 점수가 먼저 선택되도록 큰 점수일수록 앞에 저장합니다(9→0, 0→9).
        tmp_index = abs(a[i] - 9)
        tmp[tmp_index] += 1
    # index()가 첫 최댓값의 위치를 반환하므로 같은 횟수 중 가장 큰 점수가 선택됩니다.
    # 집계할 때 뒤집은 인덱스를 원래 다트 점수로 되돌립니다.
    result = abs(tmp.index(max(tmp)) - 9)
    max_index_number = max(tmp)

    print(f"#{test_case} {result} {max_index_number}")
