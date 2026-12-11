# 문자열: 순회, 반복, 이어붙이기
# 출처: 프로그래머스 코딩테스트 입문

# 문자 반복 출력하기 (문자열도 for로 한 글자씩 순회 가능 + "h"*3 = "hhh")
def solution(my_string, n):
    answer = ''
    for char in my_string:
        answer += char * n
    return answer

# 특정 문자 제거하기 (+= 는 문자열에서 "이어붙이기", 숫자의 산술덧셈과 역할이 다름)
def solution(my_string, letter):
    answer = ''
    for char in my_string:
        if char != letter:
            answer += char
    return answer

# 뒤집힌 문자열 (문자열도 리스트처럼 순서가 있는 자료라 슬라이싱 그대로 적용)
def solution(my_string):
    answer = my_string[::-1]
    return answer
