#가장 자주 맟힌 점수 몇점인가 그 점수가 몇번 나왔는가

T = int(input())
for tc in range(1,T+1):
    N = int(input())
    arr = input().strip()
    #가장많은 카운트 넣어줄 변수
    max_cnt = 0
    #가장 높은 수를 넣어줄 변수
    score = 0
	#for i 문 시작
    for i in range(N):
        #cnt += 1 해주기위해 변수 선언 (위치 중요)
        cnt = 0
        # for j 문 시작
        for j in range(N):
            # 49679를 예로 들었을때
            # i = 4 일때
            # j 가 문자열 49679를 돌기
            # i = 4 일때
            # j 가 문자열 49679돌기
            if arr[i] == arr[j]:
				#나머지도 돌며 cnt 누적합 해주기
                cnt += 1
                # arr[i] == arr[j] 가 같을때 문자열을 받아서 int로 변환하여 sc변수로 받기
                sc = int(arr[i])
		# cnt가 max_cnt보다 많다면 max_cnt = cnt로 잡기 
        # 만약 문자열에서 cnt == max_cnt 라면 arr[i] == arr[j]일때 받은 sc가 score보다 크다면 score 에 sc 넣어주기
        if cnt > max_cnt or (cnt == max_cnt and sc > score):
            max_cnt = cnt
            score = sc
    print(f"#{tc} {score} {max_cnt}")
