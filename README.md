# SQL & Python Portfolio

SQL과 Python을 실전 공공데이터로 독학하며 쌓아가는 연습 기록입니다. 데이터셋을 하나씩 가져와 "불러오기 → 정제 → SQL+Python 기본~심화 → 포트폴리오 반영 → 회고"를 한 사이클로 반복합니다.

## 학습 방법론 — "실전 데이터 사이클"

데이터셋 1개를 고르면, 다음 순서를 한 사이클로 돌립니다:

1. **불러오기·정제** — 인코딩, 결측치·중복 확인, 타입 변환 등 실무 기본기
2. **SQL+Python 기본~심화** — 같은 질문을 필요에 따라 두 도구로 교차검증하며 집계·CTE·윈도우함수·피벗까지
3. **포트폴리오 반영** — 이 저장소에 쿼리/코드와 배운 점 정리
4. **회고** — 뭘 새로 배웠는지, 어디 실무에 쓰이는지 기록

사이클이 끝나면 다음 데이터셋으로 넘어갑니다. 아래는 1번째 사이클의 결과물입니다.

## 사례 1. 실전 공공데이터 분석 + 개인 프로젝트 검증 — [`sql/11-cte-window-pivot-realdata.sql`](sql/11-cte-window-pivot-realdata.sql) · [`python/06-realdata-cleaning-and-verification.py`](python/06-realdata-cleaning-and-verification.py)

경기도 군포시 접객업소현황(공공데이터, 3,092건)으로 "불러오기 → 정제 → 기본집계 → CTE → 윈도우함수(RANK/LAG) → 피벗"까지 하나의 사이클을 SQL+pandas 병행으로 돌렸습니다. 과정에서 주소 문자열 파싱 버그(상호명에 "(주)"가 포함돼 괄호가 2번 나오는 주소에서 고정 인덱스가 깨짐)를 발견·수정했고, 날짜 공백구간에서 `LAG()`가 "전년"이 아니라 "가장 최근 이전 기록"을 가져오는 함정도 찾아냈습니다. 마지막으로, AI로 만든 개인 프로젝트("당동 노포 탐방" Claude Artifact 앱)가 실제로 쓰는 필터 조건(당동 소재+일반음식점+인허가 20년 이상)을 같은 데이터에서 코드로 재현해 126건이 정확히 일치하는 것까지 확인했습니다 — "AI가 만든 걸 쓰기만 한 것"이 아니라 그 데이터 로직을 직접 검증했다는 근거입니다.

## 폴더 구성

| 파일 | 내용 |
| --- | --- |
| [`sql/11-cte-window-pivot-realdata.sql`](sql/11-cte-window-pivot-realdata.sql) | CTE, 윈도우함수(RANK/LAG), 피벗(CASE WHEN+SUM) — 공공데이터(군포시 접객업소현황) 실전 분석 |
| [`python/06-realdata-cleaning-and-verification.py`](python/06-realdata-cleaning-and-verification.py) | pandas 데이터 정제(결측치/중복/타입변환), 문자열 파싱, groupby+rank/shift/pivot_table — 공공데이터 실전 분석 및 개인 프로젝트 검증 |
| [`notes/concepts.md`](notes/concepts.md) | SQL/Python 개념 정리 노트 (CTE, 윈도우함수, 피벗, 실무 데이터 정제) |

모든 예시 데이터는 공공데이터포털(data.go.kr)의 공개 데이터이며, 실제 회사 데이터나 개인 금융 데이터는 포함되어 있지 않습니다.
