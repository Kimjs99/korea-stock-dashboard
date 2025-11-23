# GitHub 저장소 설정 가이드

## 1. GitHub에서 저장소 생성

1. [GitHub](https://github.com)에 로그인
2. 우측 상단의 "+" 버튼 클릭 → "New repository" 선택
3. 저장소 정보 입력:
   - **Repository name**: `korea-stock-dashboard`
   - **Description**: `한국거래소 주식 데이터 대시보드 - 공공데이터포털 API 활용`
   - **Visibility**: Public 또는 Private 선택
   - **Initialize this repository with**: 체크하지 않기 (이미 로컬에 Git이 있음)
4. "Create repository" 클릭

## 2. 원격 저장소 연결

GitHub에서 저장소를 생성한 후, 다음 명령어를 실행하세요:

```bash
cd /Users/kimpro/cursorstudy/korea-stock-dashboard

# 원격 저장소 추가 (YOUR_USERNAME을 실제 GitHub 사용자명으로 변경)
git remote add origin https://github.com/YOUR_USERNAME/korea-stock-dashboard.git

# 또는 SSH를 사용하는 경우
git remote add origin git@github.com:YOUR_USERNAME/korea-stock-dashboard.git

# 원격 저장소 확인
git remote -v

# 코드 푸시
git push -u origin main
```

## 3. 향후 업데이트 방법

```bash
# 변경사항 추가
git add .

# 커밋
git commit -m "변경 내용 설명"

# GitHub에 푸시
git push origin main
```

## 4. 브랜치 관리

```bash
# 새 브랜치 생성
git checkout -b feature/새기능

# 브랜치 전환
git checkout main

# 브랜치 병합
git merge feature/새기능
```

