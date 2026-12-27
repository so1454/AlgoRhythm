'''
[SWEA 문제]26927. 다트 최다 점수 집계
다트 점수 0 ~ 9 
가장 자주 맞힌 점수는 무엇이고, 
그 점수가 몇 번 나왔는가? 
*자주 나온 점수 두개 이상이면, 숫자가 더 큰 쪽을 답으로 준다 


'''

T = int(input())

for tc in range(1, T+1):
    N = int(input())   # N: 다트의 개수 
    scores = list(map(int, input()))  # 점수가져와 리스트로 넣기 

    [ 4, 9, 6, 7, 9] 
     
    # 1. 점수별로 횟수 세기 
    counts = [0] * 10  #번호별로 등장횟수 저장할 빈 리스트 생성 

    for score in scores :  #점수 순환하면서 하나씩 점수 가져오기
        counts[score] += 1  #counts에 해당하는 점수 숫자 칸에 1 추가 


    # 2. 최빈값(가장 자주 나오는 값)과 그 값의 점수 찾기 
    max_count = counts[0]  # 최빈값 일단 count리스트 최초 값으로 지정
    max_score = 0   #최빈값의 점수도 일단 0점으로 지정

    for i in range(10) : # 0점~9점 반복하며 
        if counts[i] >= max_count :  #counts리스트 순회하며, 최빈값 비교
            # >= : 크거나 같으면 i가 어차피 더 크니까 갱신 
            max_count = counts[i]  #크거나 같으면 갱신 
            max_score = i  # 가장 자주 나온 값의 점수도 저장 

    

    print(f'#{tc} {max_score} {max_count}')