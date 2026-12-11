# 함수/반복문 응용: math.gcd, range, 누적 카운터
# 출처: 프로그래머스 코딩테스트 입문

# 분수의 덧셈 (import math + math.gcd — 통분 후 최대공약수로 약분)
import math

def solution(numer1, denom1, numer2, denom2):
    new_numer = numer1 * denom2 + numer2 * denom1
    new_denom = denom1 * denom2
    common = math.gcd(new_numer, new_denom)
    answer = [new_numer // common, new_denom // common]
    return answer

# 짝수의 합 (range(시작, 끝) — 끝값은 미포함)
def solution(n):
    answer = 0
    for i in range(1, n + 1):
        if i % 2 == 0:
            answer += i
    return answer

# 짝수 홀수 개수 (+= 1 누적 세기 — 반드시 0으로 미리 초기화해야 함,
#               안 하면 even += 1 실행 시 "기존 값"을 읽을 수 없어 NameError)
def solution(num_list):
    even = 0
    odd = 0
    for num in num_list:
        if num % 2 == 0:
            even += 1
        else:
            odd += 1
    answer = [even, odd]
    return answer

# 순서쌍의 개수 (a*b=n인 순서쌍 개수 = n의 약수 개수)
def solution(n):
    answer = 0
    for i in range(1, n + 1):
        if n % i == 0:
            answer += 1
    return answer
