-- CASE WHEN 조건분기 + 비트연산 + 윈도우 함수(RANK)
-- 출처: 프로그래머스 SQL 고득점 Kit

-- 대장균의 크기에 따라 분류하기 1 (CASE WHEN — 좁은 조건 먼저, 위에서부터 순서대로 검사)
SELECT ID,
  CASE
    WHEN SIZE_OF_COLONY <= 100 THEN 'LOW'
    WHEN SIZE_OF_COLONY <= 200 THEN 'MEDIUM'
    ELSE 'HIGH'
  END AS SIZE
FROM ECOLI_DATA
ORDER BY ID;

-- 특정 형질을 가지는 대장균 찾기 (비트연산 & — 2의 제곱수 코드가 겹치지 않는 자리를 차지)
-- 예: 1,2,4,8처럼 설계된 코드에서, 값 & 코드 != 0 이면 그 속성을 보유한 것
SELECT ID
FROM ECOLI_DATA
WHERE (GENOTYPE & 2) = 0
  AND ((GENOTYPE & 1) != 0 OR (GENOTYPE & 4) != 0)
ORDER BY ID;

-- 부모의 형질을 모두 가지는 대장균 찾기 (자기조인 + 비트연산 종합)
-- 부모의 비트가 자식에게도 전부 살아있는지 검사: 자식 & 부모 = 부모
SELECT C.ID
FROM ECOLI_DATA P
JOIN ECOLI_DATA C ON P.ID = C.PARENT_ID
WHERE (C.GENOTYPE & P.GENOTYPE) = P.GENOTYPE
ORDER BY C.ID;

-- 대장균의 크기에 따라 분류하기 2 (RANK() OVER — 등수를 숫자로 계산해 퍼센타일 분류)
-- 쿼리 끝의 ORDER BY는 "화면 표시 순서"만 정하지만, OVER(ORDER BY ...)는
-- 각 행마다 계산 가능한 숫자(등수)를 만들어낸다는 점이 핵심 차이.
SELECT ID,
  CASE
    WHEN PERCENTILE <= 0.25 THEN 'CRITICAL'
    WHEN PERCENTILE <= 0.5 THEN 'HIGH'
    WHEN PERCENTILE <= 0.75 THEN 'MEDIUM'
    ELSE 'LOW'
  END AS SIZE
FROM (
  SELECT ID,
    RANK() OVER (ORDER BY SIZE_OF_COLONY DESC) / (SELECT COUNT(*) FROM ECOLI_DATA) AS PERCENTILE
    -- 전체 개수는 스칼라 서브쿼리로 끼워넣음(바로 COUNT(*)를 섞으면 집계 충돌 발생)
  FROM ECOLI_DATA
) AS T
ORDER BY ID;
