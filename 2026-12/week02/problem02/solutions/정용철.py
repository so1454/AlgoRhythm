import sys
from pathlib import Path
sys.stdin = open(Path(__file__).with_name("input.txt"), "r", encoding="utf-8")

T = int(input())

for test_case in range(1, T + 1):
    # 알고리즘 구현
    result=0
    N,M=map(int,input().split())
    a=[list(map(int,input().split())) for _ in range(M)]
    # 기본 보드 게임판 설정
    mid=N//2
    # 아래 처럼 선언하면 같은 리스트 참조라 값이 한번에 다 바뀐데요  # 이런 10분만에 못참고 물어봤자나
    #board=[[0]* N]*N
    board=[[0] *N for _ in range(N)]
    # 흑돌 1 흰돌 2 
    board[mid-1][mid] = 1
    board[mid][mid-1] = 1
    board[mid][mid] = 2
    board[mid-1][mid-1] = 2
    # 아마 8방향 델타 탐색 
    dr=(1,1,1,-1,-1,-1,0,0)
    dc=(1,0,-1,1,0,-1,1,-1)
    for i in range(M):
        # (2, 3) 위치에 흑돌을 놓은 후의 보드는 다음과 같다. 
        # 이거 문제 미친거 맞는게 x,y 좌표지정이라 리스트에선 반대로 보임  
        # 리스트 에선 xy가 반대로니까 c,r로 선언
        c,r,color=a[i]
        # 리스트 배열로 보아야해서 -1 씩 
        r-=1
        c-=1
        # 여기까지가 보드 두기 
        board[r][c]=color
        # 8방향 탐색  파리퇴치 처럼
        for d in range(8):
            nr=r+dr[d]
            nc=c+dc[d]


    # 갯수세기 
    white=0
    black=0
    for i in range(N):
        for j in range(N):
            if board[i][j]==1:
                black+=1
            if board[i][j]==2:
                white+=1
    
        

    print(f"#{test_case} {black} {white}")
