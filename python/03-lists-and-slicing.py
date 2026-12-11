# 리스트: 인덱싱(음수 포함), 슬라이싱, 정렬, 집계
# 출처: 프로그래머스 코딩테스트 입문

# 배열의 평균값 (sum/len — .count(값)은 "특정 값의 등장횟수"라 용도가 다름)
def solution(numbers):
    answer = sum(numbers) / len(numbers)
    return answer

# 배열 두배 만들기 (for + append, 첫 반복문+배열 조합)
def solution(numbers):
    answer = []
    for num in numbers:
        answer.append(num * 2)
    return answer

# 중앙값 구하기 (sorted + 인덱싱, 홀수개 기준 — 짝수개는 가운데 두 값의 평균 필요)
def solution(array):
    answer = sorted(array)[len(array) // 2]
    return answer

# 배열 뒤집기 (슬라이싱 [::-1] — 시작/끝 생략 + 간격 -1 = 전체 역순)
def solution(num_list):
    answer = num_list[::-1]
    return answer

# 배열 자르기 (슬라이싱 [a:b+1] — 끝은 미포함이라 b까지 포함하려면 +1)
def solution(numbers, num1, num2):
    answer = numbers[num1:num2 + 1]
    return answer

# 최댓값 만들기 (1) (음수 인덱싱 [-1], [-2] — 뒤에서부터 세기)
def solution(numbers):
    sorted_numbers = sorted(numbers)
    answer = sorted_numbers[-1] * sorted_numbers[-2]
    return answer
