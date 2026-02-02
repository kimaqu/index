# Cursor IDE 자동화 가이드

## 목차
1. [Cursor + Claude API 자동화](#1-cursor--claude-api-자동화)
2. [Cursor + MCP 서버 연동](#2-cursor--mcp-서버-연동)
3. [Cursor 워크플로우 자동화](#3-cursor-워크플로우-자동화)
4. [YCU 프로젝트 자동화 예시](#4-ycu-프로젝트-자동화-예시)

---

## 1. Cursor + Claude API 자동화

### 1.1 Claude API 키 설정

#### Cursor Dashboard에서 설정
1. Cursor 설정 열기: `Cmd/Ctrl + ,`
2. `Features` → `Cloud Agents` → `Secrets` 이동
3. 새 시크릿 추가:
   - Name: `ANTHROPIC_API_KEY`
   - Value: 실제 Claude API 키
   - Scope: Repository 또는 User

#### 환경변수로 설정 (로컬)
```bash
# ~/.bashrc 또는 ~/.zshrc에 추가
export ANTHROPIC_API_KEY="your-api-key-here"
```

### 1.2 Python 스크립트로 Claude API 활용

#### 설치
```bash
pip install anthropic
```

#### 기본 사용 예시
```python
import anthropic
import os

client = anthropic.Anthropic(
    api_key=os.environ.get("ANTHROPIC_API_KEY")
)

def generate_content(prompt):
    """Claude API를 사용하여 콘텐츠 생성"""
    message = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=4096,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    return message.content[0].text

# YCU 세계관 캐릭터 생성 자동화
ycu_prompt = """
YCU 세계관 규칙에 따라 새로운 캐릭터 프로필을 생성해주세요.
캐릭터명: 백설(白雪)
종: 시베리안 허스키
특징: 백두산 지역에서 발견된 대형 변이체
"""

result = generate_content(ycu_prompt)
print(result)
```

---

## 2. Cursor + MCP 서버 연동

### 2.1 MCP (Model Context Protocol)란?

MCP는 AI 모델과 외부 데이터 소스를 연결하는 프로토콜입니다. Cursor는 MCP 서버를 통해 다양한 외부 서비스(웹 크롤링, 데이터베이스, API 등)를 AI와 연동할 수 있습니다.

### 2.2 MCP 서버 설정

#### Cursor MCP 설정 파일 위치
```
~/.cursor/mcp_config.json
```

또는 프로젝트 루트:
```
.cursor/mcp_config.json
```

#### MCP 서버 설정 예시
```json
{
  "mcpServers": {
    "web-scraper": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-puppeteer"],
      "env": {}
    },
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "/workspace"],
      "env": {}
    },
    "github": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-github"],
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "${GITHUB_TOKEN}"
      }
    }
  }
}
```

### 2.3 자주 사용되는 MCP 서버들

#### 웹 크롤링/스크래핑
```json
{
  "mcpServers": {
    "puppeteer": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-puppeteer"],
      "env": {}
    },
    "brave-search": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-brave-search"],
      "env": {
        "BRAVE_API_KEY": "${BRAVE_API_KEY}"
      }
    }
  }
}
```

#### 파일 시스템 접근
```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": [
        "-y",
        "@modelcontextprotocol/server-filesystem",
        "/workspace/prompt",
        "/workspace/군사력"
      ],
      "env": {}
    }
  }
}
```

#### Git/GitHub 연동
```json
{
  "mcpServers": {
    "git": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-git", "/workspace"],
      "env": {}
    },
    "github": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-github"],
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "${GITHUB_TOKEN}"
      }
    }
  }
}
```

### 2.4 커스텀 MCP 서버 만들기

#### Python으로 MCP 서버 구현
```python
# ycu_mcp_server.py
from mcp.server import Server, NotificationOptions
from mcp.server.models import InitializationOptions
import mcp.server.stdio
import mcp.types as types

# YCU 전용 MCP 서버
server = Server("ycu-world-server")

@server.list_tools()
async def handle_list_tools() -> list[types.Tool]:
    """사용 가능한 도구 목록 반환"""
    return [
        types.Tool(
            name="generate_character_profile",
            description="YCU 세계관 캐릭터 프로필 생성",
            inputSchema={
                "type": "object",
                "properties": {
                    "name": {"type": "string"},
                    "species": {"type": "string"},
                    "tier": {"type": "string"},
                },
                "required": ["name", "species"],
            },
        ),
        types.Tool(
            name="simulate_battle",
            description="YCU 세계관 전투 시뮬레이션",
            inputSchema={
                "type": "object",
                "properties": {
                    "character1": {"type": "string"},
                    "character2": {"type": "string"},
                    "environment": {"type": "string"},
                },
                "required": ["character1", "character2"],
            },
        ),
    ]

@server.call_tool()
async def handle_call_tool(
    name: str, arguments: dict | None
) -> list[types.TextContent | types.ImageContent | types.EmbeddedResource]:
    """도구 실행"""
    if name == "generate_character_profile":
        # 캐릭터 프로필 생성 로직
        profile = f"""
# {arguments['name']} 프로필

## 기본 정보
- 종: {arguments['species']}
- 티어: {arguments.get('tier', 'TBD')}

## 기초 물리력
- 순수 근력: [계산 필요]
- 치악력: [계산 필요]
- 충격력: [계산 필요]

## 운동 성능
- 최고 속도: [계산 필요]
- 반응 속도: [계산 필요]
"""
        return [types.TextContent(type="text", text=profile)]
    
    elif name == "simulate_battle":
        # 전투 시뮬레이션 로직
        result = f"""
# 전투 시뮬레이션: {arguments['character1']} vs {arguments['character2']}

## 환경
{arguments.get('environment', '평지')}

## 전투 진행
[시뮬레이션 결과]
"""
        return [types.TextContent(type="text", text=result)]
    
    raise ValueError(f"Unknown tool: {name}")

async def main():
    async with mcp.server.stdio.stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            InitializationOptions(
                server_name="ycu-world",
                server_version="0.1.0",
                capabilities=server.get_capabilities(
                    notification_options=NotificationOptions(),
                    experimental_capabilities={},
                ),
            ),
        )

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
```

#### MCP 서버 설정에 추가
```json
{
  "mcpServers": {
    "ycu-world": {
      "command": "python",
      "args": ["/workspace/ycu_mcp_server.py"],
      "env": {}
    }
  }
}
```

---

## 3. Cursor 워크플로우 자동화

### 3.1 GitHub Actions 연동

#### 자동 커밋 및 푸시
```yaml
# .github/workflows/auto-update.yml
name: YCU 자동 업데이트

on:
  schedule:
    - cron: '0 0 * * *'  # 매일 자정
  workflow_dispatch:  # 수동 실행 가능

jobs:
  update-profiles:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Python 설정
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      
      - name: 의존성 설치
        run: |
          pip install anthropic pyyaml
      
      - name: 프로필 업데이트
        env:
          ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}
        run: |
          python scripts/update_profiles.py
      
      - name: 변경사항 커밋
        run: |
          git config --local user.email "action@github.com"
          git config --local user.name "GitHub Action"
          git add .
          git commit -m "자동 프로필 업데이트" || echo "변경사항 없음"
          git push
```

### 3.2 자동화 스크립트 예시

#### 캐릭터 프로필 일괄 업데이트
```python
# scripts/update_profiles.py
import os
import anthropic
from pathlib import Path

client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

def read_rules():
    """YCU 규칙 읽기"""
    with open('prompt/rules.md', 'r', encoding='utf-8') as f:
        return f.read()

def update_character_profile(character_file):
    """캐릭터 프로필 업데이트"""
    rules = read_rules()
    
    with open(character_file, 'r', encoding='utf-8') as f:
        current_profile = f.read()
    
    prompt = f"""
다음 YCU 세계관 규칙을 참고하여:

{rules}

이 캐릭터 프로필을 최신 규칙에 맞게 업데이트해주세요:

{current_profile}

규칙에 맞지 않는 부분을 수정하고, 누락된 항목을 추가해주세요.
"""
    
    message = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=8192,
        messages=[{"role": "user", "content": prompt}]
    )
    
    updated_content = message.content[0].text
    
    # 백업
    backup_path = character_file.parent / f"{character_file.stem}_backup{character_file.suffix}"
    with open(backup_path, 'w', encoding='utf-8') as f:
        f.write(current_profile)
    
    # 업데이트
    with open(character_file, 'w', encoding='utf-8') as f:
        f.write(updated_content)
    
    print(f"✓ {character_file.name} 업데이트 완료")

def main():
    prompt_dir = Path('prompt')
    character_files = [
        f for f in prompt_dir.glob('*.md') 
        if f.name not in ['rules.md', 'YCU_prompt.md']
    ]
    
    for character_file in character_files:
        update_character_profile(character_file)

if __name__ == '__main__':
    main()
```

### 3.3 VSCode/Cursor Tasks 설정

#### `.vscode/tasks.json`
```json
{
  "version": "2.0.0",
  "tasks": [
    {
      "label": "YCU: 캐릭터 프로필 생성",
      "type": "shell",
      "command": "python scripts/generate_character.py ${input:characterName}",
      "problemMatcher": []
    },
    {
      "label": "YCU: 전투 시뮬레이션",
      "type": "shell",
      "command": "python scripts/battle_simulation.py ${input:character1} ${input:character2}",
      "problemMatcher": []
    },
    {
      "label": "YCU: 모든 프로필 검증",
      "type": "shell",
      "command": "python scripts/validate_profiles.py",
      "problemMatcher": []
    }
  ],
  "inputs": [
    {
      "id": "characterName",
      "type": "promptString",
      "description": "캐릭터 이름을 입력하세요"
    },
    {
      "id": "character1",
      "type": "promptString",
      "description": "첫 번째 캐릭터"
    },
    {
      "id": "character2",
      "type": "promptString",
      "description": "두 번째 캐릭터"
    }
  ]
}
```

---

## 4. YCU 프로젝트 자동화 예시

### 4.1 프로젝트 구조
```
/workspace/
├── prompt/                    # 캐릭터 프로필
├── 군사력/                    # 군사력 분석
├── scripts/                   # 자동화 스크립트
│   ├── generate_character.py # 캐릭터 생성
│   ├── battle_simulation.py  # 전투 시뮬레이션
│   ├── update_profiles.py    # 프로필 업데이트
│   └── validate_profiles.py  # 프로필 검증
├── .cursor/
│   └── mcp_config.json       # MCP 서버 설정
├── .github/
│   └── workflows/
│       └── auto-update.yml   # CI/CD
└── requirements.txt          # Python 의존성
```

### 4.2 통합 자동화 워크플로우

#### 1단계: MCP 서버 설정
```bash
# MCP 설정 디렉토리 생성
mkdir -p .cursor

# MCP 서버 설정 파일 생성
cat > .cursor/mcp_config.json << 'EOF'
{
  "mcpServers": {
    "ycu-world": {
      "command": "python",
      "args": ["scripts/ycu_mcp_server.py"],
      "env": {}
    },
    "web-search": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-brave-search"],
      "env": {
        "BRAVE_API_KEY": "${BRAVE_API_KEY}"
      }
    }
  }
}
EOF
```

#### 2단계: 자동화 스크립트 디렉토리 생성
```bash
mkdir -p scripts
```

#### 3단계: 의존성 관리
```bash
cat > requirements.txt << 'EOF'
anthropic>=0.18.0
pyyaml>=6.0
mcp>=0.9.0
python-dotenv>=1.0.0
EOF
```

#### 4단계: 환경변수 설정
```bash
cat > .env.example << 'EOF'
ANTHROPIC_API_KEY=your-claude-api-key-here
BRAVE_API_KEY=your-brave-search-api-key-here
GITHUB_TOKEN=your-github-token-here
EOF
```

### 4.3 Cursor에서 사용하기

#### Cloud Agent에서 MCP 서버 활용
Cursor의 Cloud Agent는 자동으로 설정된 MCP 서버를 감지하고 사용합니다.

예시:
```
사용자: "YCU 세계관에 맞는 새로운 캐릭터 '백설' 프로필을 생성해줘"

Cloud Agent: MCP 서버 'ycu-world'의 'generate_character_profile' 도구를 사용하여 
프로필을 생성하고 /workspace/prompt/백설.md 파일로 저장합니다.
```

#### 터미널에서 직접 실행
```bash
# 캐릭터 생성
python scripts/generate_character.py "백설" "시베리안 허스키" "High 7-C"

# 전투 시뮬레이션
python scripts/battle_simulation.py "대호" "백설"

# 모든 프로필 검증
python scripts/validate_profiles.py
```

---

## 5. 고급 자동화 팁

### 5.1 Claude API 요청 최적화

#### 배치 처리
```python
async def batch_generate_profiles(characters):
    """여러 캐릭터 프로필을 병렬로 생성"""
    import asyncio
    
    async def generate_one(char):
        # 비동기 API 호출
        return await async_generate_profile(char)
    
    results = await asyncio.gather(*[generate_one(c) for c in characters])
    return results
```

#### 캐싱 활용
```python
import functools
import pickle
from pathlib import Path

@functools.lru_cache(maxsize=128)
def get_cached_response(prompt_hash):
    """응답 캐싱으로 API 비용 절감"""
    cache_file = Path(f".cache/{prompt_hash}.pkl")
    if cache_file.exists():
        with open(cache_file, 'rb') as f:
            return pickle.load(f)
    return None

def save_to_cache(prompt_hash, response):
    cache_dir = Path(".cache")
    cache_dir.mkdir(exist_ok=True)
    with open(cache_dir / f"{prompt_hash}.pkl", 'wb') as f:
        pickle.dump(response, f)
```

### 5.2 에러 처리 및 재시도

```python
import time
from functools import wraps

def retry_on_error(max_retries=3, backoff=2):
    """API 호출 실패 시 재시도"""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(max_retries):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_retries - 1:
                        raise
                    wait_time = backoff ** attempt
                    print(f"오류 발생, {wait_time}초 후 재시도... ({attempt+1}/{max_retries})")
                    time.sleep(wait_time)
        return wrapper
    return decorator

@retry_on_error(max_retries=4, backoff=2)
def call_claude_api(prompt):
    return client.messages.create(...)
```

---

## 6. 보안 고려사항

### 6.1 API 키 관리
- ❌ 코드에 직접 하드코딩 금지
- ✅ 환경변수 또는 Cursor Secrets 사용
- ✅ `.env` 파일은 `.gitignore`에 추가

### 6.2 .gitignore 설정
```gitignore
# API 키 및 환경변수
.env
.env.local

# 캐시
.cache/
**/*_backup.md

# Python
__pycache__/
*.pyc
*.pyo
venv/
.venv/

# Cursor
.cursor/local_*
```

---

## 7. 참고 자료

### 공식 문서
- [Anthropic Claude API](https://docs.anthropic.com/claude/reference/getting-started-with-the-api)
- [Model Context Protocol](https://modelcontextprotocol.io/)
- [Cursor Documentation](https://cursor.sh/docs)

### MCP 서버 레지스트리
- [Official MCP Servers](https://github.com/modelcontextprotocol/servers)
- [Community MCP Servers](https://github.com/topics/mcp-server)

---

## 문의 및 기여

이 가이드에 대한 질문이나 개선 사항이 있다면 이슈를 등록해주세요.
