# YCU (YoungJea Creative Universe) 프로젝트

현실 물리법칙 기반의 전투 시뮬레이션 세계관 프로젝트입니다.

## 📁 프로젝트 구조

```
/workspace/
├── prompt/                    # 캐릭터 프로필
│   ├── rules.md              # YCU 세계관 규칙
│   ├── YCU_prompt.md         # YCU 프롬프트
│   └── *.md                  # 캐릭터 프로필 파일들
├── 군사력/                    # 군사력 분석
├── scripts/                   # 자동화 스크립트
│   ├── generate_character.py # 캐릭터 생성
│   ├── battle_simulation.py  # 전투 시뮬레이션
│   └── validate_profiles.py  # 프로필 검증
├── .cursor/                   # Cursor IDE 설정
│   └── mcp_config.json       # MCP 서버 설정
└── simulations/               # 전투 시뮬레이션 결과
```

## 🚀 시작하기

### 1. 의존성 설치

```bash
pip3 install -r requirements.txt
```

### 2. 환경변수 설정

`.env.example`을 `.env`로 복사하고 API 키를 설정하세요:

```bash
cp .env.example .env
# .env 파일을 열어 실제 API 키를 입력
```

**또는** Cursor Dashboard에서 설정:
1. Cursor 설정 열기: `Cmd/Ctrl + ,`
2. `Features` → `Cloud Agents` → `Secrets`
3. `ANTHROPIC_API_KEY` 추가

### 3. MCP 서버 설정 (선택사항)

`.cursor/mcp_config.json` 파일이 이미 설정되어 있습니다. 추가 MCP 서버를 사용하려면 이 파일을 수정하세요.

## 📖 사용법

### 캐릭터 프로필 생성

```bash
python3 scripts/generate_character.py <이름> <종> [티어]
```

예시:
```bash
python3 scripts/generate_character.py 백설 시베리안허스키 High-7-C
```

### 전투 시뮬레이션

```bash
python3 scripts/battle_simulation.py <캐릭터1> <캐릭터2> [환경]
```

예시:
```bash
python3 scripts/battle_simulation.py Saitama Satoru_Gojo 도심지
```

결과는 `simulations/` 디렉토리에 저장됩니다.

### 프로필 검증

```bash
python3 scripts/validate_profiles.py
```

모든 캐릭터 프로필이 YCU 규칙을 준수하는지 확인합니다.

## 🎯 Cursor Tasks 사용

Cursor IDE에서 `Cmd/Ctrl + Shift + P`를 누르고 `Tasks: Run Task`를 선택하면:

- **YCU: 캐릭터 프로필 생성**
- **YCU: 전투 시뮬레이션**
- **YCU: 모든 프로필 검증**

태스크를 GUI로 실행할 수 있습니다.

## 🤖 Cursor Cloud Agent 활용

Cursor의 Cloud Agent는 MCP 서버를 자동으로 감지합니다. 다음과 같이 요청하세요:

```
"YCU 세계관에 맞는 새로운 캐릭터 '백설' 프로필을 생성해줘"
"사이타마와 고죠 사토루의 전투를 시뮬레이션 해줘"
```

## 📚 자동화 가이드

자세한 자동화 방법은 [`Cursor_자동화_가이드.md`](./Cursor_자동화_가이드.md)를 참조하세요.

주요 내용:
- Cursor + Claude API 자동화
- MCP 서버 연동 및 커스터마이징
- GitHub Actions를 통한 CI/CD
- 고급 자동화 팁

## 🔐 보안

- ❌ API 키를 절대 코드에 하드코딩하지 마세요
- ✅ `.env` 파일 또는 Cursor Secrets 사용
- ✅ `.env` 파일은 `.gitignore`에 포함되어 있습니다

## 📊 VS배틀위키 티어 시스템

| 티어 | 설명 | 예시 |
|------|------|------|
| 10-C | 평균적인 동물 수준 | 고양이, 설치류 |
| 9-C | 약한 인간 수준 | 진돗개, 작은 포식자 |
| 8-C | 건물 파괴 수준 | 소형 차량 파괴 가능 |
| 7-C | 마을 파괴 수준 | 대형 구조물 완파 가능 |
| High 6-C | 큰 섬 수준 | 섬 전체를 파괴 가능 |

## 🔗 참고 자료

- [YCU 세계관 규칙](./prompt/rules.md)
- [Cursor 자동화 가이드](./Cursor_자동화_가이드.md)
- [Anthropic Claude API](https://docs.anthropic.com/)
- [Model Context Protocol](https://modelcontextprotocol.io/)

## 📝 라이선스

이 프로젝트는 개인 창작 프로젝트입니다.
