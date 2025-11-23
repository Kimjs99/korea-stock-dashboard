# 변경 이력

## [1.0.0] - 2025-01-23

### 추가
- 공공데이터포털 API를 통한 한국 주식 데이터 수집 기능
- 가격 기준 상위 50개 주식 대시보드
- 검색 기능 (종목명, 코드)
- 시장별 필터링 (코스피/코스닥/코넥스)
- 테이블 정렬 기능
- 날짜 선택 기능 (원하는 날짜의 데이터 조회)
- 독립 실행 가능한 HTML 파일 (dashboard.html)
- 반응형 웹 디자인

### 기술 스택
- Backend: Flask (Python)
- Frontend: HTML5, CSS3, JavaScript
- API: 공공데이터포털 (data.go.kr)

### 파일 구조
- `app.py`: Flask 서버 및 API 엔드포인트
- `templates/index.html`: 메인 대시보드 페이지
- `dashboard.html`: 독립 실행 가능한 HTML 파일
- `requirements.txt`: Python 의존성
- `docs/`: 문서 폴더

