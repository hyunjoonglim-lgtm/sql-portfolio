-- 케이스 스터디: 가계부 데이터 품질 점검 (0단계)
-- 실제 운영 중인 개인 가계부 DB(PostgreSQL/Supabase)에서 수행한 점검을, 동일한 구조의
-- 가상 데이터로 재구성한 것입니다. 실제 금액·날짜·메모는 포함되어 있지 않습니다.
-- (원칙: 개인 재무 데이터 분석은 로컬에서만 진행, 공개 저장소엔 가상데이터로만 반영)

CREATE TABLE fake_transactions (
  id serial PRIMARY KEY,
  occurred_at date NOT NULL,
  description text,
  amount numeric NOT NULL,          -- 항상 양수로 기록(수입/지출은 direction으로 구분)
  direction text CHECK (direction IN ('in', 'out')),
  category_id int,
  memo text
);

-- 0-1. 전체 규모 + 기간 확인
-- (주의: MIN/MAX는 양 끝만 확인할 뿐 중간 결측 구간은 잡아내지 못한다 -> 0-3 참고)
SELECT COUNT(*) AS total_rows, MIN(occurred_at) AS first_date, MAX(occurred_at) AS last_date
FROM fake_transactions;

-- 0-2. 컬럼별 NULL 비율 (COUNT(*) vs COUNT(컬럼) 차이로 결측 확인)
SELECT
  COUNT(*) AS total_rows,
  COUNT(category_id) AS has_category,
  COUNT(memo) AS has_memo
FROM fake_transactions;

-- 0-3. 완전히 빈 달 탐지
-- GROUP BY는 실제 존재하는 행에만 그룹을 만들기 때문에, 거래가 0건인 달은
-- 결과에서 그냥 사라져 "결측"으로 드러나지 않는다(조용히 숨는 함정).
-- generate_series로 "있어야 할 모든 달"을 먼저 만든 뒤, LEFT JOIN + IS NULL로
-- 실제 데이터와 매칭 안 된 달 = 완전히 빈 달을 찾는다.
WITH expected_months AS (
  SELECT generate_series(
    date_trunc('month', (SELECT MIN(occurred_at) FROM fake_transactions)),
    date_trunc('month', (SELECT MAX(occurred_at) FROM fake_transactions)),
    interval '1 month'
  ) AS month_start
)
SELECT m.month_start AS missing_month
FROM expected_months m
LEFT JOIN fake_transactions t ON date_trunc('month', t.occurred_at) = m.month_start
WHERE t.id IS NULL;

-- 0-4. 금액 이상값 체크
-- "항상 양수" 같은 스키마 주석은 DB가 강제하는 규칙이 아니므로 실제 데이터로 직접 검증해야 한다.
SELECT
  MIN(amount) AS min_amount,
  MAX(amount) AS max_amount,
  ROUND(AVG(amount), 0) AS avg_amount,
  COUNT(*) FILTER (WHERE amount <= 0) AS non_positive_count
FROM fake_transactions;

-- 0-5. 중복의심 거래 (같은 날짜+금액+내용이 2번 이상 찍혔는지)
SELECT occurred_at, amount, description, COUNT(*) AS occurrences
FROM fake_transactions
GROUP BY occurred_at, amount, description
HAVING COUNT(*) > 1;

-- 연도별 분포 (EXTRACT — PostgreSQL은 MySQL의 YEAR()/MONTH() 대신
-- EXTRACT(단위 FROM 날짜) 하나로 연도/월/분기를 전부 처리한다)
SELECT EXTRACT(YEAR FROM occurred_at) AS year, COUNT(*) AS transaction_count
FROM fake_transactions
GROUP BY year
ORDER BY year;

-- 거래일 중앙값 (PERCENTILE_DISC — date 타입은 보간이 불가능해 CONT 대신 DISC 사용)
SELECT PERCENTILE_DISC(0.5) WITHIN GROUP (ORDER BY occurred_at) AS median_date
FROM fake_transactions;
