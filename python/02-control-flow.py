# 조건문: if/elif/else, and, in/not in
# 출처: 프로그래머스 코딩테스트 입문

# 각도기 (elif 체인 — SQL CASE WHEN과 동일 원리, 처음 참인 조건에서 멈춘다)
def solution(angle):
    if angle < 90:
        answer = 1
    elif angle == 90:
        answer = 2
    elif angle < 180:
        answer = 3
    else:
        answer = 4
    return answer

# 점의 위치 구하기 (and로 두 조건 동시 확인)
def solution(dot):
    x = dot[0]
    y = dot[1]
    if x > 0 and y > 0:
        answer = 1
    elif x < 0 and y > 0:
        answer = 2
    elif x < 0 and y < 0:
        answer = 3
    else:
        answer = 4
    return answer

# 모음 제거 (not in — 여러 글자를 한 번에 비교, != 를 5번 나열하는 대신)
def solution(my_string):
    answer = ''
    for char in my_string:
        if char not in "aeiou":
            answer += char
    return answer
