#!/usr/bin/env python3
"""
YCU 세계관 캐릭터 프로필 자동 생성 스크립트
"""
import os
import sys
import anthropic
from pathlib import Path

def read_rules():
    """YCU 세계관 규칙 읽기"""
    rules_path = Path(__file__).parent.parent / 'prompt' / 'rules.md'
    with open(rules_path, 'r', encoding='utf-8') as f:
        return f.read()

def generate_character_profile(name: str, species: str, tier: str = None):
    """
    캐릭터 프로필 생성
    
    Args:
        name: 캐릭터 이름
        species: 종 (예: 백두산호랑이, 시베리안 허스키)
        tier: VS배틀위키 티어 (선택사항)
    """
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        print("❌ ANTHROPIC_API_KEY 환경변수가 설정되지 않았습니다.")
        print("Cursor Dashboard > Cloud Agents > Secrets에서 설정하세요.")
        sys.exit(1)
    
    client = anthropic.Anthropic(api_key=api_key)
    rules = read_rules()
    
    tier_info = f"\n- 목표 티어: {tier}" if tier else ""
    
    prompt = f"""다음 YCU 세계관 규칙에 따라 캐릭터 프로필을 생성해주세요:

{rules}

## 캐릭터 정보
- 이름: {name}
- 종: {species}{tier_info}

## 요구사항
1. 모든 능력치를 현실적이고 구체적인 수치로 제시
2. VS배틀위키 티어 시스템에 맞게 티어 책정
3. 생태적 배경과 심리적 특성 포함
4. 마크다운 형식으로 작성

프로필을 완전하게 작성해주세요."""

    print(f"🔄 '{name}' 캐릭터 프로필 생성 중...")
    
    message = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=8192,
        messages=[{"role": "user", "content": prompt}]
    )
    
    profile_content = message.content[0].text
    
    # 파일 저장
    output_path = Path(__file__).parent.parent / 'prompt' / f'{name}.md'
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(profile_content)
    
    print(f"✅ 프로필 생성 완료: {output_path}")
    print(f"\n📊 사용된 토큰:")
    print(f"  - 입력: {message.usage.input_tokens}")
    print(f"  - 출력: {message.usage.output_tokens}")
    
    return profile_content

def main():
    if len(sys.argv) < 3:
        print("사용법: python generate_character.py <이름> <종> [티어]")
        print("예시: python generate_character.py 백설 시베리안허스키 High-7-C")
        sys.exit(1)
    
    name = sys.argv[1]
    species = sys.argv[2]
    tier = sys.argv[3] if len(sys.argv) > 3 else None
    
    generate_character_profile(name, species, tier)

if __name__ == '__main__':
    main()
