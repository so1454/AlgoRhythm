 T = int(input())
# 여러개의 테스트 케이스가 주어지므로, 각각을 처리합니다.
for test_case in range(1, T + 1):
    N = int(input())
    dart_arr = list(map(int, input()))
     
    tmp_count = [0] * 10
     
    # result
    max_count = 0
    max_num = -1
     
    for d in dart_arr :
        tmp_count[d] +=1
     
    for d in range(10) :
        if max_count <= tmp_count[d] :
            max_count = tmp_count[d]
            max_num = d
 
     
    print(f'#{test_case} {max_num} {max_count}')
                                    
