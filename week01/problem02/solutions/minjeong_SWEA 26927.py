"""문제 풀이 템플릿
이름: 조민정
1주차 / 필수2
SWEA 26927.다트 최다 점수 집계 / 링크: https://swexpertacademy.com/main/code/userProblem/userProblemDetail.do?contestProbId=AZ6wpCyaHYnHBIQj&
2026-12-05(토) / 소요 시간: 50분
상태: 복습 필요
접근: Counting Array
시간 복잡도: O(N)
공간 복잡도: O(N)
막힌 점 / 실패 원인:
-카운팅 배열을 통해 점수별 등장 횟수까지는 올바르게 집계했으나, 최빈 점수를 구하는 과정에서 원본 문자열을 다시 순회하여 중복 출력이 발생함.
-최대 등장 횟수가 동일한 경우, 가장 큰 점수를 선택하는 동점 처리 로직을 고려하지 못함.
-반복문 내부에서 max()를 반복 호출하고, 결과를 즉시 출력하여 불필요한 연산이 발생함.
참고한 힌트·자료:
-ChatGPT를 활용한 기존 풀이의 설계 오류 분석
-문제에서 제공한 Input/Output을 활용한 테스트 케이스별 실행 과정 분석
-카운팅 배열의 인덱스와 요소의 관계 및 변수 갱신 원리
배운 점:
-카운팅 배열에서 인덱스는 점수, 요소는 해당 점수의 등장 횟수를 의미함.
-원본 데이터를 가공한 이후에는 필요한 정보에 따라 순회 대상을 적절하게 선택해야 함.
-인덱스를 오름차순으로 탐색하면서 결과 변수를 덮어쓰면 별도의 동점 처리 조건문 없이 가장 큰 점수를 선택할 수 있음.
-데이터 집계, 결과 탐색, 결과 갱신, 최종 출력 단계를 구분하여 설계해야 함.
-반복 횟수가 고정되어 있다면 반복문이 존재하더라도 O(1)로 평가할 수 있음.
-시간복잡도가 동일한 알고리즘이라도 불필요한 반복 연산을 제거하여 실행 효율을 개선할 수 있음.
"""

import sys

input = sys.stdin.readline


def solve():
    # 입력 형식에 맞춰 구현하세요.
    # 다트 판의 수 T 입력받기(1~50)
    T = int(input())
    for tc in range(1, T+1):
        # 던진 다트의 수 N 입력받기(5~100)
        N=int(input())
        # score 입력받기(0~9). 첫째자리가 0이 올 수 있기 때문에 문자열로 입력받기
        score = input()
        # count 배열로 인덱스마다 횟수 세기(0~9)
        arr_cnt = [0] * 10
        # count 배열 저장 확인
        #print(arr_cnt)  # [0,0,0,0,0,0,0,0,0,0]
        for sc in score:
            arr_cnt[int(sc)] += 1
        # max_cnt 변수 설정    
        max_cnt = max(arr_cnt)
        
        # 카운팅 배열 arr_cnt에서 최댓값을 가지는 idx 반환하기
        for idx in range(10):
            # range(10)은 작은 인덱스부터 큰 인덱스로 탐색하기 때문에, 등장 횟수가 같더라도 가장 큰 점수가 마지막에 저장
            if arr_cnt[idx] == max_cnt:
                result = idx
    
        print(f'#{tc} {result} {max_cnt}')


if __name__ == "__main__":
    solve()
