# 📊 한국거래소 주식 데이터 대시보드

공공데이터포털(data.go.kr) API를 활용한 한국거래소 주식 데이터 대시보드 프로젝트입니다.

## 🎯 프로젝트 목표

- 공공데이터포털을 통한 한국거래소 주식 데이터 수집
- 직관적인 대시보드 UI 제공
- 주식 가격, 거래량, 등락률 등 주요 지표 시각화
- 종목 검색 및 관심 종목 관리 기능

## 🛠️ 기술 스택

- **Frontend**: HTML5, CSS3, JavaScript (Vanilla JS)
- **Backend**: Flask (Python 3.8+)
- **API**: 공공데이터포털 (data.go.kr) - 한국거래소 주식 데이터
- **Dependencies**: Flask, Flask-CORS, Requests

## 🔑 API 설정

### 공공데이터포털 API 키 발급
1. [공공데이터포털](https://www.data.go.kr/) 회원가입
2. 원하는 주식 데이터 API 검색 및 신청
3. 서비스 키 발급
4. `.env` 파일에 API 키 저장

### 환경 변수 설정
```bash
# .env 파일 생성
DATA_GO_KR_API_KEY=your_api_key_here
```

## 📁 프로젝트 구조

```
korea-stock-dashboard/
├── app.py                 # Flask 서버 및 API 엔드포인트
├── dashboard.html         # 독립 실행 가능한 HTML 파일
├── templates/
│   └── index.html         # 메인 대시보드 페이지
├── docs/
│   ├── API_GUIDE.md       # API 사용 가이드
│   └── API_REFERENCE.txt  # API 참조 문서
├── requirements.txt       # Python 의존성
├── run.sh                 # 실행 스크립트
├── README.md              # 프로젝트 문서
├── TODO.md                # 투두리스트
├── CHANGELOG.md           # 변경 이력
└── .gitignore             # Git 무시 파일
```

## 🚀 시작하기

### 필수 요구사항
- Python 3.8 이상
- 공공데이터포털 API 키 (이미 포함됨)

### 설치 및 실행

1. **의존성 설치**
```bash
pip install -r requirements.txt
```

2. **서버 실행**
```bash
python app.py
```

3. **브라우저에서 접속**
   - **방법 1**: 서버를 통한 접속
     ```
     http://localhost:5000
     ```
   - **방법 2**: 독립 HTML 파일 사용
     ```
     서버 실행 후 dashboard.html 파일을 브라우저로 열기
     ```

### 주요 기능
- ✅ 공공데이터포털 API를 통한 주식 데이터 수집
- ✅ 종가 기준 상위 50개 주식 자동 정렬
- ✅ 반응형 웹 대시보드 UI
- ✅ 종목명, 시장구분, 가격, 등락률, 거래량, 시가총액 표시
- ✅ 실시간 데이터 새로고침 기능
- ✅ 종목 검색 기능 (종목명, 코드)
- ✅ 시장별 필터링 (코스피/코스닥/코넥스)
- ✅ 테이블 정렬 기능 (모든 컬럼)
- ✅ 날짜 선택 기능 (원하는 날짜의 데이터 조회)
- ✅ 독립 실행 가능한 HTML 파일 제공

## 📚 참고 자료

- [공공데이터포털](https://www.data.go.kr/)
- [공공데이터포털 API 가이드](https://www.data.go.kr/tcs/dss/selectApiDataDetailView.do?publicDataPk=15094708)

---

**프로젝트 시작일**: 2025년 1월

