# 연산자/타입 기초
# 출처: 프로그래머스 코딩테스트 입문
# 참고: 프로그래머스는 모든 문제의 함수명을 'solution'으로 고정한다(채점 규칙).
#       이 파일은 각 문제를 독립된 블록으로 모아둔 개념 노트라 한 번에 실행되지 않는다.

# 두 수의 합 구하기
def solution(num1, num2):
    answer = num1 + num2
    return answer

# 몫 구하기 (// : 몫 나눗셈, 소수점 버림)
def solution(num1, num2):
    answer = num1 // num2
    return answer

# 나머지 구하기 (% : 나머지)
def solution(num1, num2):
    answer = num1 % num2
    return answer

# 두 수의 나눗셈 (int() : 반올림이 아니라 소수점 버림으로 "타입만" 변환)
def solution(num1, num2):
    answer = int((num1 / num2) * 1000)
    return answer

# 숫자 비교하기 (== : 비교, = : 대입 — 서로 다른 기호)
def solution(num1, num2):
    if num1 == num2:
        answer = 1
    else:
        answer = -1
    return answer
