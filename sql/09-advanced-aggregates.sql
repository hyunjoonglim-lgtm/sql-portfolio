-- FLOOR 버킷팅 + COUNT(*) FILTER + 정렬 필요한 집계함수(WITHIN GROUP)
-- 출처: 프로그래머스 SQL 고득점 Kit + 가계부 실전 DB 응용(PostgreSQL)

-- 가격대 별 상품 개수 구하기
-- FLOOR는 나눗셈과 무관한 범용 "내림" 함수다(FLOOR(7.8)=7).
-- 나눗셈과 조합하면 구간 버킷팅이 된다: PRICE/10000 -> 소수 -> FLOOR로 내림 -> *10000으로 구간 최소값 복원.
SELECT FLOOR(PRICE / 10000) * 10000 AS PRICE_GROUP, COUNT(*) AS PRODUCTS
FROM PRODUCT
GROUP BY PRICE_GROUP
ORDER BY PRICE_GROUP ASC;

-- COUNT(*) FILTER (WHERE 조건) — 한 SELECT에서 서로 다른 조건의 개수를
-- CASE WHEN보다 간결하게 여러 개 뽑을 수 있다.
SELECT
  COUNT(*) AS total_count,
  COUNT(*) FILTER (WHERE amount <= 0) AS non_positive_count
FROM transactions;

-- WITHIN GROUP — "정렬 기준이 필요한" 집계함수의 필수 연결어(JOIN의 ON과 같은 역할).
-- PERCENTILE_CONT: 두 값을 보간(섞어서 새 값을 만듦) / PERCENTILE_DISC: 보간 없이 실제값 그대로 반환.
-- date 타입처럼 보간 결과를 담을 자리가 없는 타입엔 PERCENTILE_CONT가 에러 -> PERCENTILE_DISC로 대체.
SELECT PERCENTILE_DISC(0.5) WITHIN GROUP (ORDER BY occurred_at) AS median_date
FROM transactions;

-- MODE() WITHIN GROUP — 최빈값(Python의 .count()+set() 조합을 함수 하나로 대체)
SELECT MODE() WITHIN GROUP (ORDER BY category_id) AS most_common_category
FROM transactions;
