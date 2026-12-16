# 실전 데이터 분석: 경기도 군포시 접객업소현황 (공공데이터, data.go.kr, 2026-09-21 기준 3,092건)
# SQL(11-cte-window-pivot-realdata.sql)과 같은 질문을 pandas로도 풀어보며 교차검증한 기록.

import pandas as pd
import sqlite3

df = pd.read_csv("경기도 군포시 접객업소현황_20260921.csv", encoding="cp949")
conn = sqlite3.connect(":memory:")

# 1. 정제: 결측치/중복 확인, 날짜 타입 변환
df.isnull().sum()           # 5개 컬럼 전부 결측치 0건
df.duplicated().sum()       # 완전 중복행 0건
df['인허가일자'] = pd.to_datetime(df['인허가일자'])   # object(문자열) -> datetime64

# 정제가 끝난 뒤에는 SQL에 복사해둔 테이블도 다시 갱신해야 한다 (안 하면 DB엔 정제 전 데이터가 남음)
df.to_sql("restaurants", conn, index=False, if_exists="replace")

# 2. 주소 문자열에서 "동" 이름 추출
# "소재지 주소 (도로명)" 끝 괄호 안에 동 이름이 들어있는데, 상호명에 "(주)"가 포함된 주소
# (예: "... (주)이마트산본점 1층 (산본동)")에서는 괄호가 2개 이상 나옴.
# 고정 인덱스 [1](두 번째 조각)을 쓰면 중간 조각을 잘못 가져오는 버그가 있어,
# 항상 "마지막 조각"을 가져오는 음수 인덱스 [-1]로 수정함.
df['동'] = (
    df['소재지 주소 (도로명)']
    .str.split('(').str[-1]
    .str.split(',').str[0]
    .str.rstrip(')')
)
df['동'].value_counts()
# -> 산본동 1,303건으로 1위. 남은 0.3%(10건) 정도는 원본 데이터 자체의 입력 오류라 허용오차로 넘김.

# 3. 업종별 분포 (SQL 쿼리 1번과 교차검증)
df['업종명'].value_counts()
# -> 일반음식점 2,250건, SQL GROUP BY 결과와 완전히 일치

# 4. 연도별 추이 (SQL의 CTE와 같은 질문, pandas 버전)
df['연도'] = df['인허가일자'].dt.year
df.groupby('연도').size()

# 5. 윈도우함수(RANK)의 pandas 버전: 연도별 업종 순위
# groupby(['연도','업종명'])까지는 행이 줄어들지만(여기까지는 GROUP BY와 동일),
# 그 뒤 groupby('연도')['개수'].rank(...)는 행을 줄이지 않고 순위만 덧붙인다.
counts = df.groupby(['연도', '업종명']).size().reset_index(name='개수')
counts['순위'] = counts.groupby('연도')['개수'].rank(ascending=False)

# 6. 윈도우함수(LAG)의 pandas 버전: 전년대비 증감
yearly_df = df.groupby('연도').size().reset_index(name='개업수')
yearly_df['전년개업수'] = yearly_df['개업수'].shift(1)   # SQL의 LAG()와 동일한 역할
yearly_df['증감'] = yearly_df['개업수'] - yearly_df['전년개업수']

# 7. 피벗 (pandas는 전용 함수 한 줄로 끝남 - SQL의 CASE WHEN+SUM 대비)
counts.pivot_table(index='연도', columns='업종명', values='개수', fill_value=0)

# 8. 검증: "당동 노포 탐방" 개인 프로젝트(별도 세션에서 AI로 만든 Claude Artifact 앱)가
# 실제로 쓰는 필터 조건을 원본 데이터에서 그대로 재현 - "AI가 만든 걸 쓰기만" 한 게 아니라
# 그 앱이 쓰는 데이터 선정 로직을 직접 코드로 검증했다는 근거.
verified_count = df[
    (df['동'] == '당동') &
    (df['업종명'] == '일반음식점') &
    (df['인허가일자'] <= '2006-12-15')
].shape[0]
# -> 126건, 앱(당동 노포 탐방)에 기록된 "당동 소재 20년 이상 음식점 126곳"과 정확히 일치 확인 (2026-12-16)
