# 📡 공공데이터포털 API 가이드

## 공공데이터포털 API 사용 방법

### 1. 회원가입 및 API 신청

1. [공공데이터포털](https://www.data.go.kr/) 접속
2. 회원가입 (일반회원 또는 기관회원)
3. 검색창에 "한국거래소" 또는 "주식" 검색
4. 원하는 API 선택 및 신청
5. 승인 대기 (보통 즉시 또는 1-2일 소요)

### 2. 서비스 키 발급

1. 마이페이지 > 개발계정 > 인증키(서비스키) 확인
2. 서비스 키 복사
3. `.env` 파일에 `DATA_GO_KR_API_KEY`로 저장

### 3. 주요 한국거래소 관련 API

#### 추천 검색 키워드
- "한국거래소"
- "주식시세"
- "KRX"
- "증권시세"
- "주식정보"

#### 일반적인 API 엔드포인트 구조
```
http://apis.data.go.kr/{기관코드}/service/{서비스명}/{오퍼레이션명}
?serviceKey={서비스키}
&numOfRows={한페이지결과수}
&pageNo={페이지번호}
&{기타파라미터}
```

### 4. API 호출 예시

#### Python 예시
```python
import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv('DATA_GO_KR_API_KEY')
BASE_URL = 'http://apis.data.go.kr/1160100/service/GetStockSecuritiesInfoService'

def get_stock_data():
    url = f'{BASE_URL}/getStockPriceInfo'
    params = {
        'serviceKey': API_KEY,
        'numOfRows': 10,
        'pageNo': 1,
        'resultType': 'json'  # 또는 'xml'
    }
    
    response = requests.get(url, params=params)
    return response.json()
```

#### JavaScript/Node.js 예시
```javascript
const axios = require('axios');
require('dotenv').config();

const API_KEY = process.env.DATA_GO_KR_API_KEY;
const BASE_URL = 'http://apis.data.go.kr/1160100/service/GetStockSecuritiesInfoService';

async function getStockData() {
  const url = `${BASE_URL}/getStockPriceInfo`;
  const params = {
    serviceKey: API_KEY,
    numOfRows: 10,
    pageNo: 1,
    resultType: 'json'
  };
  
  const response = await axios.get(url, { params });
  return response.data;
}
```

### 5. 응답 형식

#### JSON 응답 예시
```json
{
  "response": {
    "header": {
      "resultCode": "00",
      "resultMsg": "NORMAL_SERVICE"
    },
    "body": {
      "items": [
        {
          "basDt": "20250101",
          "srtnCd": "005930",
          "itmsNm": "삼성전자",
          "clpr": "75000",
          "vs": "1500",
          "fltRt": "2.04"
        }
      ],
      "numOfRows": 10,
      "pageNo": 1,
      "totalCount": 100
    }
  }
}
```

### 6. 주의사항

- **API 호출 제한**: 일일 호출 횟수 제한이 있으므로 캐싱 전략 필요
- **서비스 키 보안**: 서비스 키는 절대 공개 저장소에 올리지 않기
- **응답 형식**: API마다 XML 또는 JSON 지원 여부 확인
- **데이터 업데이트**: 실시간 데이터가 아닐 수 있으므로 업데이트 주기 확인
- **에러 처리**: API 서비스 중단, 호출 제한 초과 등 상황 대비

### 7. 유용한 링크

- [공공데이터포털](https://www.data.go.kr/)
- [API 활용 가이드](https://www.data.go.kr/tcs/dss/selectApiDataDetailView.do)
- [개발자 포럼](https://www.data.go.kr/iim/api/selectAPIAcountView.do)

---

**참고**: 실제 사용할 API의 정확한 엔드포인트와 파라미터는 공공데이터포털에서 확인한 API 문서를 참조하세요.



