'''
[문제]SWEA 1486. 장훈이의 높은 선반 
탑 높이 = 점원 1명이면, 그 점원의 키 / 2명 이상이면, 탑 만든 모든 점원의 키의 합 
탑 높이가 B이상인 경우 선반 위 물건 사용 가능 
=> 높이 B이상인 탑 중 높이가 가장 낮은 탑은? 
=> 탑의 높이와 B의 차이가 가장 작은 것 출력하기 
'''

T = int(input())
for tc in range(1, T+1):
    #----------- dfs 작성 코드-----------------------------------
    def dfs(idx, current_sum):  #idx: 점원 번호, current_sum : 점원 키 총합
        global min_diff

        # 가지치기(종료조건)
        if current_sum >= B : # 탑의높이가 B이상이 되면, 
            min_diff = min(min_diff, current_sum -B) # 최솟값 갱신
            return # 종료

        if idx == N: # 모든 점원 다 확인 했으면
            return  # 종료

        dfs( idx+1, current_sum + heights[idx] ) #현재 점원을 탑에 포함 시키는 경우 (current_sum에 더함)
        dfs( idx+1, current_sum ) # 현재점원 포함하지 않는 경우 (current_sum안더하고 그대로 넘김)



    N, B = map(int, input().split())  # N명의 점원,  선반 높이 B
    heights = list(map(int, input().split())) # 점원들의 키의 합 

    min_diff = float('inf')  # 최솟값 설정 (무한대)
    #dfs 호출
    dfs(0,0)




    #----------------- 내가 원래 작성했던 코드 ---------------------
    # for height in heights: # 점원 키 하나씩 돌면서
    #     total = height_sum + height # 키 합산하기 

    #     if total >= B : #B이상이면, 물건 사용 가능
    #         #최솟값 갱신을 어케 하지? 
    #         if min_total > total : 
    #             min_total = total 
    #     else:  # B미만이면 다음 점원 이어서 쌓기 
    #         continue 
             

    print(f'#{tc} {min_diff}')