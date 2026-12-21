# 사이클 2: 당동 노포 126건(사이클1의 서브셋) + 전국 백년가게 인증리스트(공공데이터, 1,511건)
# sql.sql과 같은 질문을 pandas로 먼저 풀고 교차검증한 기록

import pandas as pd
import sqlite3

# 0. 당동 126건 재구성 (사이클1과 동일한 필터)
df = pd.read_csv("경기도 군포시 접객업소현황_20260921.csv", encoding="cp949")
df['인허가일자'] = pd.to_datetime(df['인허가일자'])
df['동'] = df['소재지 주소 (도로명)'].str.split('(').str[-1].str.split(',').str[0].str.rstrip(')')
dangdong = df[(df['동'] == '당동') & (df['업종명'] == '일반음식점') & (df['인허가일자'] <= '2006-12-15')].copy()

# 백년가게 리스트 불러오기
baekyeon = pd.read_csv("소상공인시장진흥공단_전국 백년가게 지정리스트 현황 정보_20260820.csv", encoding="cp949")

# 1. JOIN: 당동 식당 중 "백년가게" 인증받은 곳은?
# 이름만으로 매칭 -> 전남 여수시의 동명 "까치식당"이 섞여 들어오는 오매칭 발견
pd.merge(dangdong, baekyeon, left_on="업소명", right_on="업체명", how="inner")  # 3건(오매칭 포함)

# 해결: 백년가게 쪽을 먼저 "군포" 주소로 필터링한 뒤 다시 매칭
baekyeon_gunpo = baekyeon[baekyeon['업체주소'].str.contains('군포', na=False)]
pd.merge(dangdong, baekyeon_gunpo, left_on="업소명", right_on="업체명", how="inner")  # 정확히 2건: 군포식당, 제일황소

# 전체 126건을 유지하면서 인증여부만 덧붙이기 (SQL LEFT JOIN과 동일)
result = pd.merge(dangdong, baekyeon_gunpo, left_on="업소명", right_on="업체명", how="left")
result['업체명'].notna().sum()  # 2

# 2. 날짜 차이 계산: 개업 후 몇 년째인지, Top 5
dangdong['영업일수'] = (pd.Timestamp.now() - dangdong['인허가일자']).dt.days
dangdong['영업년수'] = (dangdong['영업일수'] / 365).round(1)
dangdong.sort_values('영업년수', ascending=False).head(5)[['업소명', '인허가일자', '영업년수']]
# -> 군포식당(59.2년) 1위, 오딧세이(41.5)·조선족궨점(41.3)·천지순대국(40.6)·박은자맛사랑본점(40.1)

# 3. 그룹별 최솟값 "행 전체" 가져오기: 연대별 최고령 식당
# idxmin()으로 "그룹별 최솟값을 가진 행 번호"를 찾고, .loc[]로 그 행 전체를 꺼냄
# -> SQL의 서브쿼리+JOIN 2단계 우회보다 훨씬 간결함(각 도구의 강약점이 다른 사례)
dangdong['연대'] = (dangdong['인허가일자'].dt.year // 10) * 10
dangdong.loc[dangdong.groupby('연대')['인허가일자'].idxmin()][['연대', '업소명', '인허가일자']]
# -> 1960년대: 군포식당 / 1980년대: 오딧세이 / 1990년대: 윤대감참숯불갈비 / 2000년대: 버거운버거 군포당동점

# 4. 리뷰 커버리지: 아직 리뷰 큐레이션이 안 된 식당
# 리뷰 데이터는 CSV가 아니라 별도 앱(당동노포탐방)에만 있어 직접 리스트로 기준을 만듦
reviewed = ['군포식당', '제일황소', '청학골', '재래식흑염소', '왕치킨']
dangdong[~dangdong['업소명'].isin(reviewed)]  # 121건, 다음 리서치 대상
