#!/usr/bin/env python3
"""
YCU 캐릭터 프로필 검증 스크립트
"""
import os
import sys
from pathlib import Path
import re

def validate_profile(profile_path: Path):
    """
    캐릭터 프로필이 YCU 규칙을 준수하는지 검증
    """
    with open(profile_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    issues = []
    warnings = []
    
    # 필수 섹션 확인
    required_sections = [
        '기초 물리력',
        '운동 성능',
        '티어'
    ]
    
    for section in required_sections:
        if section not in content:
            issues.append(f"필수 섹션 누락: {section}")
    
    # 필수 능력치 확인
    required_stats = {
        '기초 물리력': ['순수 근력', '치악력', '충격력', '절단력', '물리 내구도'],
        '운동 성능': ['최고 속도', '가속도', '지속 능력', '반응 속도', '방향 전환', '수직 도약']
    }
    
    for category, stats in required_stats.items():
        if category in content:
            for stat in stats:
                if stat not in content:
                    warnings.append(f"권장 능력치 누락 ({category}): {stat}")
    
    # 티어 형식 확인
    tier_pattern = r'티어[:\s]+(?:10-C|9-C|9-B|9-A|8-C|8-B|8-A|7-C|7-B|7-A|6-C|High 6-C|Low 6-B)'
    if not re.search(tier_pattern, content):
        warnings.append("VS배틀위키 티어 형식이 정확하지 않거나 누락됨")
    
    # 수치 데이터 확인
    if '[계산 필요]' in content or '[TBD]' in content or '[미정]' in content:
        warnings.append("미완성 데이터 발견 ([계산 필요], [TBD], [미정] 등)")
    
    return issues, warnings

def main():
    prompt_dir = Path(__file__).parent.parent / 'prompt'
    
    # rules.md와 YCU_prompt.md는 제외
    exclude_files = {'rules.md', 'YCU_prompt.md'}
    
    profile_files = [
        f for f in prompt_dir.glob('*.md')
        if f.name not in exclude_files
    ]
    
    if not profile_files:
        print("⚠️  검증할 캐릭터 프로필이 없습니다.")
        sys.exit(0)
    
    print("🔍 YCU 캐릭터 프로필 검증 중...\n")
    print("="*80)
    
    total_issues = 0
    total_warnings = 0
    
    for profile_file in profile_files:
        issues, warnings = validate_profile(profile_file)
        
        status = "✅" if not issues else "❌"
        print(f"\n{status} {profile_file.name}")
        
        if issues:
            print(f"  🔴 문제점 ({len(issues)}개):")
            for issue in issues:
                print(f"     - {issue}")
            total_issues += len(issues)
        
        if warnings:
            print(f"  ⚠️  경고 ({len(warnings)}개):")
            for warning in warnings:
                print(f"     - {warning}")
            total_warnings += len(warnings)
        
        if not issues and not warnings:
            print("  ✨ 완벽합니다!")
    
    print("\n" + "="*80)
    print(f"\n📊 검증 결과:")
    print(f"  - 검증한 프로필: {len(profile_files)}개")
    print(f"  - 문제점: {total_issues}개")
    print(f"  - 경고: {total_warnings}개")
    
    if total_issues > 0:
        print(f"\n❌ {total_issues}개의 문제를 수정해야 합니다.")
        sys.exit(1)
    elif total_warnings > 0:
        print(f"\n⚠️  {total_warnings}개의 경고가 있지만 프로필은 유효합니다.")
        sys.exit(0)
    else:
        print("\n✅ 모든 프로필이 완벽합니다!")
        sys.exit(0)

if __name__ == '__main__':
    main()
