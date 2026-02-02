#!/usr/bin/env python3
"""
YCU 세계관 전투 시뮬레이션 스크립트
"""
import os
import sys
import anthropic
from pathlib import Path
from datetime import datetime

def read_character_profile(name: str):
    """캐릭터 프로필 읽기"""
    profile_path = Path(__file__).parent.parent / 'prompt' / f'{name}.md'
    if not profile_path.exists():
        raise FileNotFoundError(f"'{name}' 캐릭터 프로필을 찾을 수 없습니다: {profile_path}")
    
    with open(profile_path, 'r', encoding='utf-8') as f:
        return f.read()

def read_rules():
    """YCU 세계관 규칙 읽기"""
    rules_path = Path(__file__).parent.parent / 'prompt' / 'rules.md'
    with open(rules_path, 'r', encoding='utf-8') as f:
        return f.read()

def simulate_battle(char1_name: str, char2_name: str, environment: str = "평지"):
    """
    전투 시뮬레이션 실행
    
    Args:
        char1_name: 첫 번째 캐릭터 이름
        char2_name: 두 번째 캐릭터 이름
        environment: 전투 환경 (기본값: 평지)
    """
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        print("❌ ANTHROPIC_API_KEY 환경변수가 설정되지 않았습니다.")
        sys.exit(1)
    
    client = anthropic.Anthropic(api_key=api_key)
    
    print(f"📖 캐릭터 프로필 로딩 중...")
    try:
        char1_profile = read_character_profile(char1_name)
        char2_profile = read_character_profile(char2_name)
        rules = read_rules()
    except FileNotFoundError as e:
        print(f"❌ {e}")
        sys.exit(1)
    
    prompt = f"""다음 YCU 세계관 규칙에 따라 전투 시뮬레이션을 진행해주세요:

{rules}

## 전투 참가자

### {char1_name}
{char1_profile}

### {char2_name}
{char2_profile}

## 전투 환경
{environment}

## 요구사항
1. 각 캐릭터의 프로필 능력치를 정확히 반영
2. 물리법칙에 따른 현실적인 전투 묘사
3. 극도로 세밀하고 생생한 장면 묘사
4. 환경 피해 및 상호작용 포함
5. 의학적으로 정확한 부상 묘사
6. 전투 결과 분석 포함

전투 시뮬레이션을 시작해주세요."""

    print(f"\n⚔️  전투 시뮬레이션 실행 중: {char1_name} vs {char2_name}")
    print(f"🌍 환경: {environment}\n")
    
    message = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=16000,
        messages=[{"role": "user", "content": prompt}]
    )
    
    simulation_result = message.content[0].text
    
    # 결과 저장
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_dir = Path(__file__).parent.parent / 'simulations'
    output_dir.mkdir(exist_ok=True)
    
    output_path = output_dir / f'{char1_name}_vs_{char2_name}_{timestamp}.md'
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(f"# 전투 시뮬레이션: {char1_name} vs {char2_name}\n\n")
        f.write(f"**환경**: {environment}  \n")
        f.write(f"**시뮬레이션 일시**: {datetime.now().strftime('%Y년 %m월 %d일 %H:%M:%S')}\n\n")
        f.write("---\n\n")
        f.write(simulation_result)
    
    print("\n" + "="*80)
    print(simulation_result)
    print("="*80)
    
    print(f"\n✅ 시뮬레이션 완료: {output_path}")
    print(f"\n📊 사용된 토큰:")
    print(f"  - 입력: {message.usage.input_tokens}")
    print(f"  - 출력: {message.usage.output_tokens}")
    
    return simulation_result

def main():
    if len(sys.argv) < 3:
        print("사용법: python battle_simulation.py <캐릭터1> <캐릭터2> [환경]")
        print("예시: python battle_simulation.py Saitama Satoru_Gojo 도심지")
        sys.exit(1)
    
    char1 = sys.argv[1]
    char2 = sys.argv[2]
    environment = sys.argv[3] if len(sys.argv) > 3 else "평지"
    
    simulate_battle(char1, char2, environment)

if __name__ == '__main__':
    main()
