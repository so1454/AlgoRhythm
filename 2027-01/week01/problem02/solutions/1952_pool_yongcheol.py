# SWEA 1952. 수영장
import sys
from pathlib import Path

input_path = Path(__file__).resolve().parent.parent / "input.txt"
sys.stdin = input_path.open("r", encoding="utf-8")

T = int(input())
# idx는 다음에 결제할 달의 인덱스(0 = 1월), total은 지금까지 낸 금액입니다.
# 각 호출에서 이용권 하나를 고르고, 그 이용권이 끝난 다음 달부터 다시 탐색합니다.
def dfs(idx,total):
    global result
    # 남은 달에 드는 비용은 0 이상입니다. 이미 최솟값을 넘었다면
    # 이후에 어떤 이용권을 골라도 더 저렴해질 수 없습니다.
    if total>result: # 가지치기 진작 토탈값이 result 값보다 크면 그 깊이는 진작끝 
        return
    # 11월(idx=10)이나 12월(idx=11)에 3개월권을 사면 다음 idx는 13 또는 14입니다.
    # idx == 12만 검사하면 plans[13]이나 plans[14]를 읽게 되므로 >= 12로 확인합니다.
    if idx>=12: # 조건문 주의 끝날떄 == 으로 해서 이미 진작끝 13,14일때도 있는데 마지막달 계산 불가로 인해 
        # +3 개월 문제 때문에 아래 계산식 range of index 뜸 
        result=min(result,total)
        return
    # plans[idx]는 이번 달 이용 일수입니다. 이용일이 0일이면 추가 비용 없이 넘어갑니다.
    # 일권계산 # 그값에 idx 곱하고  더합 
    dfs(idx+1,total+day*plans[idx])
    # 이용 일수에 상관없이 한 달 요금만 내고 다음 달로 넘어갑니다.
    #월권계산 # 
    dfs(idx+1,total+month)
    # 이번 달부터 연속 3개월을 한 번에 결제하므로 중간 두 달의 요금은 따로 더하지 않습니다.
    #3개월권 계산 
    dfs(idx+3,total+three_months)


for test_case in range(1, T + 1):
    day, month, three_months, year = map(int, input().split())
    plans = list(map(int, input().split()))

    # 1년권 하나로 모든 달을 이용할 수 있으므로 그 가격을 초기 최솟값으로 둡니다.
    # DFS에서 찾은 조합이 더 비싸면 1년권 가격이 그대로 정답입니다.
    result = year

    # TODO: 풀이를 작성하세요.
    # 1월부터 누적 비용 0원으로 탐색합니다.
    dfs(0,0)

    print(f"#{test_case} {result}")
#
