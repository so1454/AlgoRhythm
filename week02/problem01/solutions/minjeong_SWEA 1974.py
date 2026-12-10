"""문제 풀이 템플릿
이름: 조민정
2주차 / 필수1
SWEA 1974.스도쿠 검증 / 링크: https://swexpertacademy.com/main/code/problem/problemDetail.do?contestProbId=AV5Psz16AYEDFAUq
2026-12-09(수) / 소요 시간: 70분
상태: 복습 필요
접근: Counting Array, 완전탐색
자료구조: 1차원 배열, 2차원 배열
핵심 문법: 중첩 반복문, range(), break, or
시간 복잡도: O(N^2), 9x9 고정 시 O(1)
공간 복잡도: O(N^2), 9x8 고정 시 O(1)
막힌 점 / 실패 원인:
-2차원 배열 입력 및 전체 요소 탐색까지는 구현했으나, 가로·세로·3×3 영역을 검증하기 위한 구체적인 반복문 설계에서 어려움을 겪음.
-중복 발견 시 바로 출력하는 방식으로 접근하여 테스트 케이스별 출력 결과를 관리하는 방법을 고려하지 못함.
-가로와 세로를 하나의 반복문에서 검증하기 위한 인덱스 활용 및 카운팅 배열의 독립적인 관리 방법이 필요했음.
-3×3 영역의 시작 좌표와 영역 내부의 탐색 범위를 설정하는 데 어려움을 겪음.
배운 점:
-복잡한 문제는 입력, 조건별 검증, 결과 출력 등 작은 단위로 분리하여 접근할 수 있음.
-카운팅 배열은 최빈값 탐색뿐만 아니라 숫자의 중복 여부를 판단하는 데에도 활용할 수 있음.
-grid[i][j]와 grid[j][i]를 활용하여 하나의 이중 반복문에서 가로와 세로를 동시에 검증할 수 있음.
-서로 다른 검증 영역의 데이터를 독립적으로 관리하기 위해 카운팅 배열의 초기화 위치를 정확히 설정해야 함.
-부분 배열 탐색 시 시작 좌표를 결정하는 반복문과 영역 내부를 탐색하는 반복문을 구분해야 함.
-플래그 변수와 break를 활용하여 중복 출력을 방지하고 불필요한 탐색을 줄일 수 있음.
-중첩 반복문에서 break는 자신을 포함하는 가장 가까운 반복문만 종료함.
-시간복잡도는 중첩 반복문의 개수가 아닌 실제 반복 범위와 연산 횟수를 기준으로 판단해야 함.
"""

import sys

input = sys.stdin.readline


def solve():
    #T = int(input())
    for tc in range(1, T+1):
        grid = [list(map(int, input().split())) for _ in range(9)]
        # 2차원 배열 입력 확인
        #for i in range(9):
            #for j in range(9):
                #print(grid[i][j], end=&apos; &apos;)
            #print()
        
        # 1~9까지 중복없이 존재하는지(가로, 세로, 3x3)
    
        # 결과 저장할 변수 -> 정상이라고 가정하고 시작
        result = 1
    
        # 1. 가로 검증
        for i in range(9):
            # 카운팅 배열 생성 -> 행마다 초기화***
            arr_cnt = [0] *10
            
            for j in range(9):
                # 등장 횟수 집계
                arr_cnt[grid[i][j]] += 1
            # 중복 발생 조건
            if max(arr_cnt) >= 2:
                # 잘못된 조건 발견
                result = 0
                # 불필요한 탐색 줄이기
                break
                
        # 2. 세로 검증 -> 가로 검증 코드에서 인덱스만 변경
        for i in range(9):
            arr_cnt = [0] * 10
            
            for j in range(9):
                arr_cnt[grid[j][i]] += 1
            
            if max(arr_cnt) >= 2:
                result = 0
                break
                
        # 가로, 세로 검증 동시 검증
        #result = 1

        # cf. 가로 및 세로 동시 검증
        #for i in range(9):
            # 카운팅 배열 초기화
            #row_cnt = [0] * 10  # 가로
            #col_cnt = [0] * 10  # 세로

            #for j in range(9):
                # 가로 등장 횟수 집계
                #row_cnt[grid[i][j]] += 1

                # 세로 등장 횟수 집계
                #col_cnt[grid[j][i]] += 1

            # 가로 또는 세로에서 중복 발생
            #if max(row_cnt) >= 2 or max(col_cnt) >= 2:
                #result = 0
                #break
        
        # 3. 3x3 검증 -> 가장 많이 막히는 부분
        # 작은 네모 시작점 잡기
        # (0,0) (0,3) (0,6)
        # (3,0) (3,3) (3,6)
        # (6,0) (6,3) (6,6)
        
        # 9개 영역 시작 좌표 모두 탐색
        for si in range(0, 9, 3):
            for sj in range(0, 9, 3):
                
                # 카운팅 배열 초기화
                arr_cnt = [0] * 10
                
                # 안에서 세 칸씩 탐색
                for i in range(si, si+3):
                    for j in range(sj, sj+3):
                        arr_cnt[grid[i][j]] += 1
                        
                if arr_cnt[grid[i][j]] >= 2:
                    result = 0
                    break
            
        print(f'#{tc} {result}')
            


if __name__ == "__main__":
    solve()
