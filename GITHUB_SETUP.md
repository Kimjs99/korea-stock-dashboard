# GitHub 저장소 설정 가이드

## 📝 단계별 가이드

### 1단계: GitHub 웹사이트에서 저장소 생성

1. [GitHub](https://github.com)에 로그인
2. 우측 상단의 **"+"** 버튼 클릭 → **"New repository"** 선택
3. 저장소 정보 입력:
   - **Repository name**: `korea-stock-dashboard`
   - **Description**: `한국거래소 주식 데이터 대시보드 - 공공데이터포털 API 활용`
   - **Visibility**: Public 또는 Private 선택
   - ⚠️ **중요**: "Add a README file", "Add .gitignore", "Choose a license" 등은 **모두 체크하지 않기** (이미 로컬에 파일이 있음)
4. **"Create repository"** 클릭

### 2단계: 터미널에서 명령어 실행

**명령어는 GitHub 웹사이트가 아니라, 여러분의 컴퓨터 터미널(명령줄)에서 실행해야 합니다!**

#### macOS/Linux 사용자:

1. **터미널 앱 열기**
   - macOS: `Cmd + Space` → "터미널" 또는 "Terminal" 검색
   - 또는 Finder에서 "응용 프로그램" → "유틸리티" → "터미널"

2. **프로젝트 폴더로 이동**
   ```bash
   cd /Users/kimpro/cursorstudy/korea-stock-dashboard
   ```

3. **원격 저장소 연결** (YOUR_USERNAME을 실제 GitHub 사용자명으로 변경)
   ```bash
   git remote add origin https://github.com/YOUR_USERNAME/korea-stock-dashboard.git
   ```
   
   예시:
   ```bash
   git remote add origin https://github.com/kimpro/korea-stock-dashboard.git
   ```

4. **연결 확인**
   ```bash
   git remote -v
   ```
   
   다음과 같이 표시되면 성공:
   ```
   origin  https://github.com/YOUR_USERNAME/korea-stock-dashboard.git (fetch)
   origin  https://github.com/YOUR_USERNAME/korea-stock-dashboard.git (push)
   ```

5. **코드 푸시 (업로드)**
   ```bash
   git push -u origin main
   ```
   
   - 처음 실행 시 GitHub 로그인 창이 나타날 수 있습니다
   - Personal Access Token을 사용해야 할 수도 있습니다

#### Windows 사용자:

1. **명령 프롬프트(CMD) 또는 PowerShell 열기**
   - `Win + R` → `cmd` 입력 → Enter
   - 또는 시작 메뉴에서 "명령 프롬프트" 검색

2. **프로젝트 폴더로 이동**
   ```cmd
   cd C:\Users\kimpro\cursorstudy\korea-stock-dashboard
   ```
   (경로는 실제 프로젝트 위치에 맞게 수정)

3. **나머지 명령어는 macOS와 동일**

### 3단계: GitHub에서 확인

명령어 실행 후 [GitHub 저장소 페이지](https://github.com/YOUR_USERNAME/korea-stock-dashboard)를 새로고침하면 파일들이 업로드된 것을 확인할 수 있습니다.

---

## 🔐 인증 문제 해결

### Personal Access Token 사용 (권장)

GitHub에서 Personal Access Token을 생성하여 사용하는 것이 더 안전합니다:

1. GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic)
2. "Generate new token" 클릭
3. 권한 선택: `repo` 체크
4. 토큰 생성 후 복사
5. 푸시 시 비밀번호 대신 토큰 입력

### SSH 키 사용 (고급)

SSH 키를 설정하면 매번 비밀번호를 입력할 필요가 없습니다:

```bash
# SSH 키 생성 (이미 있다면 생략)
ssh-keygen -t ed25519 -C "your_email@example.com"

# SSH 키를 GitHub에 등록
# 생성된 공개 키를 복사
cat ~/.ssh/id_ed25519.pub

# GitHub → Settings → SSH and GPG keys → New SSH key
# 복사한 키를 붙여넣기

# 원격 저장소를 SSH로 변경
git remote set-url origin git@github.com:YOUR_USERNAME/korea-stock-dashboard.git
```

---

## 📋 명령어 요약

```bash
# 1. 프로젝트 폴더로 이동
cd /Users/kimpro/cursorstudy/korea-stock-dashboard

# 2. 원격 저장소 연결 (YOUR_USERNAME 변경 필요)
git remote add origin https://github.com/YOUR_USERNAME/korea-stock-dashboard.git

# 3. 연결 확인
git remote -v

# 4. 코드 푸시
git push -u origin main
```

---

## ❓ 문제 해결

### "remote origin already exists" 오류
```bash
# 기존 원격 저장소 제거 후 다시 추가
git remote remove origin
git remote add origin https://github.com/YOUR_USERNAME/korea-stock-dashboard.git
```

### "Authentication failed" 오류
- Personal Access Token 사용
- 또는 SSH 키 설정

### "Permission denied" 오류
- 저장소 이름과 사용자명이 정확한지 확인
- 저장소가 Private인 경우 접근 권한 확인

---

## 🎉 완료!

모든 명령어가 성공적으로 실행되면 GitHub에서 프로젝트를 확인할 수 있습니다!
