-- 실전 데이터 분석: 경기도 군포시 접객업소현황 (공공데이터, data.go.kr, 2026-09-21 기준 3,092건)
-- 기초(GROUP BY) -> CTE -> 윈도우함수(RANK/LAG) -> 피벗까지, 실무 사이클로 연습한 기록.
-- sqlite3(파이썬 내장 경량 DB)에 pandas로 읽은 CSV를 복사해 넣고(df.to_sql), 이 쿼리들을 실행함.

-- 1. 기본: 업종별 분포 (가장 많은 업종은?)
SELECT 업종명, COUNT(*) AS 개수
FROM restaurants
GROUP BY 업종명
ORDER BY 개수 DESC;
-- -> 일반음식점 2,250개로 압도적 1위

-- 2. CTE: 연도별 개업수 추이
-- "WITH 이름 AS (1단계 계산)" 으로 이름표를 붙이고, 그 이름을 테이블처럼 재사용.
WITH yearly AS (
    SELECT strftime('%Y', 인허가일자) AS 연도, COUNT(*) AS 개업수
    FROM restaurants
    GROUP BY 연도
)
SELECT * FROM yearly
ORDER BY 연도;
-- -> 1967년 1건 -> 2022년 213건 피크

-- 3. 윈도우함수(RANK): 연도별 업종 순위
-- GROUP BY만으로는 행이 합쳐져서 "그룹 안에서의 순위"를 매길 수 없음.
-- 먼저 (연도, 업종명)으로 한 단계 더 잘게 묶어두고, PARTITION BY 연도로 그 안에서만 순위를 매김.
WITH yearly_type AS (
    SELECT strftime('%Y', 인허가일자) AS 연도, 업종명, COUNT(*) AS 개수
    FROM restaurants
    GROUP BY 연도, 업종명
)
SELECT *,
       RANK() OVER (PARTITION BY 연도 ORDER BY 개수 DESC) AS 순위
FROM yearly_type
ORDER BY 연도;

-- 4. 윈도우함수(LAG): 전년대비 증감
-- 주의: 1967->1983처럼 연속되지 않는 구간이 있으면, LAG가 "진짜 전년"이 아니라
-- "데이터에 있는 가장 최근 이전 연도" 값을 가져와 증감이 왜곡될 수 있음.
-- 실제로 매년 기록이 끊기지 않는 1989년 이후 구간에서만 "전년대비"로 해석하는 게 안전함.
WITH yearly AS (
    SELECT strftime('%Y', 인허가일자) AS 연도, COUNT(*) AS 개업수
    FROM restaurants
    GROUP BY 연도
)
SELECT *,
       LAG(개업수) OVER (ORDER BY 연도) AS 전년개업수,
       개업수 - LAG(개업수) OVER (ORDER BY 연도) AS 증감
FROM yearly
ORDER BY 연도;
-- -> 2022년(+45) 피크, 2023년(-42) 급감

-- 5. 피벗(CASE WHEN + SUM): 연도 x 업종 교차표
-- SQLite엔 전용 PIVOT 문법이 없어서, 업종마다 "해당하면 1 아니면 0"인 임시 깃발을 만들고
-- SUM+GROUP BY로 모으는 방식으로 대체. (pandas의 pivot_table 한 줄과 대비되는 SQL의 약점.)
SELECT strftime('%Y', 인허가일자) AS 연도,
       SUM(CASE WHEN 업종명='일반음식점' THEN 1 ELSE 0 END) AS 일반음식점,
       SUM(CASE WHEN 업종명='휴게음식점' THEN 1 ELSE 0 END) AS 휴게음식점,
       SUM(CASE WHEN 업종명='유흥주점영업' THEN 1 ELSE 0 END) AS 유흥주점영업,
       SUM(CASE WHEN 업종명='제과점영업' THEN 1 ELSE 0 END) AS 제과점영업,
       SUM(CASE WHEN 업종명='단란주점' THEN 1 ELSE 0 END) AS 단란주점
FROM restaurants
GROUP BY 연도
ORDER BY 연도;
