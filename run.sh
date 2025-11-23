#!/bin/bash
# 한국 주식 대시보드 실행 스크립트

echo "🚀 한국 주식 대시보드 시작 중..."

# 가상환경이 있으면 활성화
if [ -d "venv" ]; then
    source venv/bin/activate
fi

# 의존성 확인 및 설치
if ! python3 -c "import flask" 2>/dev/null; then
    echo "📦 의존성 설치 중..."
    pip3 install -r requirements.txt
fi

# 서버 실행
echo "🌐 서버 시작: http://localhost:5000"
python3 app.py



