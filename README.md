# SQL & Python Portfolio

회계·재무 실무 경험을 바탕으로 SQL과 Python을 독학하며 쌓아가는 연습 기록입니다. 프로그래머스 문제들을 풀면서 배운 개념을 정리하고, 실제 회계 업무(매입-세금계산서 대사 등)·가계부 데이터 분석과 어떻게 연결되는지 함께 기록합니다.

## 왜 이걸 만들었나

경리·회계 실무(매입/매출 대사, 세금계산서 검증 등)를 하면서 데이터를 손으로 맞춰보던 작업들이, 사실 SQL의 JOIN·GROUP BY·HAVING으로 표현되는 작업이라는 걸 공부하며 알게 됐습니다. 회계 도메인 지식 + SQL/Python을 함께 가진 사람이 되기 위한 학습 기록입니다.

## 대표 사례 3가지

전체 파일을 다 보지 않아도 핵심을 빠르게 보실 수 있도록, 가장 설명이 될 만한 사례 3개를 먼저 정리했습니다.

### 1. 가계부 데이터 품질 점검 — [`sql/10-data-quality-case-study.sql`](sql/10-data-quality-case-study.sql)
개인 가계부 DB(3,000건+)를 실제로 점검하며 설계한 쿼리입니다. "날짜 범위(MIN/MAX)만 확인하면 중간에 거래가 0건인 달이 있어도 못 잡아낸다"는 점을 발견하고, `generate_series`로 "있어야 할 모든 달"을 만든 뒤 `LEFT JOIN` + `IS NULL`로 결측 구간을 찾아내는 쿼리를 직접 설계했습니다. `COUNT(*) FILTER`로 금액 이상값(0 이하)도 함께 점검합니다. (실제 데이터는 비공개, 가상데이터로 재구성)

### 2. 그룹별 최댓값에 해당하는 행 통째로 가져오기 — [`sql/05-having-subquery.sql`](sql/05-having-subquery.sql)
"카테고리별로 가장 비싼/인기있는 항목의 전체 정보"를 구할 때, `GROUP BY`만으로는 집계 안 된 컬럼(상품명 등)이 어느 행 것인지 보장되지 않는다는 함정을 겪고, 서브쿼리로 그룹별 최댓값을 먼저 구한 뒤 원본과 재조인(JOIN)하는 패턴으로 해결했습니다.

### 3. 계층구조(조직도·카테고리 트리) 조회 — [`sql/07-self-join.sql`](sql/07-self-join.sql)
부모-자식 관계만 담긴 테이블에, 같은 속성 테이블을 "부모 확인용"과 "자식 출력용"으로 서로 다른 별칭으로 두 번 JOIN해서 계층 데이터를 풀어내는 패턴입니다.

### 4. 실전 공공데이터 분석 + 개인 프로젝트 검증 — [`sql/11-cte-window-pivot-realdata.sql`](sql/11-cte-window-pivot-realdata.sql) · [`python/06-realdata-cleaning-and-verification.py`](python/06-realdata-cleaning-and-verification.py)
경기도 군포시 접객업소현황(공공데이터, 3,092건)으로 "불러오기 → 정제 → 기본집계 → CTE → 윈도우함수(RANK/LAG) → 피벗"까지 하나의 사이클을 SQL+pandas 병행으로 돌렸습니다. 과정에서 주소 문자열 파싱 버그(상호명에 "(주)"가 포함돼 괄호가 2번 나오는 주소에서 고정 인덱스가 깨짐)를 발견·수정했고, 날짜 공백구간에서 `LAG()`가 "전년"이 아니라 "가장 최근 이전 기록"을 가져오는 함정도 찾아냈습니다. 마지막으로, AI로 만든 개인 프로젝트("당동 노포 탐방" Claude Artifact 앱)가 실제로 쓰는 필터 조건(당동 소재+일반음식점+인허가 20년 이상)을 같은 데이터에서 코드로 재현해 126건이 정확히 일치하는 것까지 확인했습니다 — "AI가 만든 걸 쓰기만 한 것"이 아니라 그 데이터 로직을 직접 검증했다는 근거입니다.

## 학습 로드맵

- **SQL**: 1주 SELECT/WHERE/ORDER BY → 2주 GROUP BY/집계함수 → 3주 JOIN → 4주 포트폴리오 정리를 한 사이클로 반복하며 기초를 다졌고, 이후 CTE·윈도우함수(RANK/LAG)·피벗까지 실전 공공데이터로 확장했습니다. 지금은 데이터셋을 바꿔가며 "불러오기 → 정제 → SQL+Python 기본~심화 → 포트폴리오 반영 → 회고"를 한 사이클로 반복하는 방식으로 공부 중입니다.
- **Python**: 기초 문법(연산자/조건문/반복문/리스트/문자열/함수)을 프로그래머스 "코딩테스트 입문" 문제로 다졌고, 이후 pandas(결측치/중복 점검, 날짜 타입 변환, 문자열 파싱, groupby/rank/shift/pivot_table)로 SQL과 같은 질문을 교차검증하며 실전 데이터를 다루는 중입니다.

## 폴더 구성

### SQL

| 파일 | 내용 |
| --- | --- |
| [`sql/01-select-where-orderby.sql`](sql/01-select-where-orderby.sql) | SELECT, WHERE, ORDER BY 기초 |
| [`sql/02-groupby-aggregate.sql`](sql/02-groupby-aggregate.sql) | COUNT/SUM/MAX/MIN/AVG, GROUP BY |
| [`sql/03-conditions.sql`](sql/03-conditions.sql) | LIKE, OR, BETWEEN |
| [`sql/04-join.sql`](sql/04-join.sql) | INNER JOIN, LEFT JOIN, 테이블 간 열 비교 |
| [`sql/05-having-subquery.sql`](sql/05-having-subquery.sql) | HAVING, 서브쿼리, 그룹별 최댓값 행 가져오기 |
| [`sql/06-group-by-having-duplicates.sql`](sql/06-group-by-having-duplicates.sql) | GROUP BY 여러 컬럼 + HAVING으로 중복/재구매 탐지 |
| [`sql/07-self-join.sql`](sql/07-self-join.sql) | 같은 테이블을 두 번 JOIN하는 계층구조(자기참조) 조회 |
| [`sql/08-case-when-bitwise-window.sql`](sql/08-case-when-bitwise-window.sql) | CASE WHEN 조건분기, 비트연산, RANK() 윈도우함수 |
| [`sql/09-advanced-aggregates.sql`](sql/09-advanced-aggregates.sql) | FLOOR 버킷팅, COUNT(*) FILTER, WITHIN GROUP(PERCENTILE/MODE) |
| [`sql/10-data-quality-case-study.sql`](sql/10-data-quality-case-study.sql) | 가계부 데이터 품질점검 케이스 스터디(결측구간 탐지 등, 가상데이터) |
| [`sql/11-cte-window-pivot-realdata.sql`](sql/11-cte-window-pivot-realdata.sql) | CTE, 윈도우함수(RANK/LAG), 피벗(CASE WHEN+SUM) — 공공데이터(군포시 접객업소현황) 실전 분석 |
| [`notes/concepts.md`](notes/concepts.md) | SQL 개념 정리 노트 (헷갈렸던 부분·실수 기록 포함) |

### Python

| 파일 | 내용 |
| --- | --- |
| [`python/01-operators-and-types.py`](python/01-operators-and-types.py) | 연산자, 타입변환(int) |
| [`python/02-control-flow.py`](python/02-control-flow.py) | if/elif/else, and, in/not in |
| [`python/03-lists-and-slicing.py`](python/03-lists-and-slicing.py) | 인덱싱(음수 포함), 슬라이싱, 정렬/집계 |
| [`python/04-strings.py`](python/04-strings.py) | 문자열 순회, 반복, 이어붙이기 |
| [`python/05-functions-and-loops.py`](python/05-functions-and-loops.py) | math.gcd, range, 누적 카운터 |
| [`python/06-realdata-cleaning-and-verification.py`](python/06-realdata-cleaning-and-verification.py) | pandas 데이터 정제(결측치/중복/타입변환), 문자열 파싱, groupby+rank/shift/pivot_table — 공공데이터 실전 분석 및 개인 프로젝트 검증 |
| [`python/notes/concepts.md`](python/notes/concepts.md) | Python 개념 정리 노트 |

## 회계 실무와의 연결

- **JOIN** — 매입장(위하고)과 세금계산서(이카운트) 데이터를 거래처명·날짜·금액 같은 공통 키로 맞춰보던 매입대사 작업과 같은 원리입니다.
- **LEFT JOIN + IS NULL** — "세금계산서는 있는데 매입장엔 없는 거래"처럼, 한쪽에만 있고 다른 쪽엔 없는 데이터를 찾아내는 데 씁니다. 같은 원리로 가계부 데이터의 "거래가 0건인 달"도 찾아낼 수 있습니다.
- **외래키** — 매입장의 거래처코드가 거래처 마스터의 거래처코드를 가리키는 것과 같은 구조입니다.

모든 예시 데이터는 프로그래머스 문제에서 제공한 공개 샘플 데이터이거나, 공공데이터포털(data.go.kr)의 공개 데이터이거나, 실제 가계부 데이터를 가상으로 재구성한 것이며, 실제 회사 데이터나 개인 금융 데이터는 포함되어 있지 않습니다.
