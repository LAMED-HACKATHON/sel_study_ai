"""
AI 응답 파싱 유틸리티
"""
from typing import Tuple, List


def parse_feedback_summary(reply: str) -> Tuple[str, List[str], List[str]]:
    """
    피드백 요약 응답 파싱
    
    Args:
        reply: AI 생성 응답 텍스트
    
    Returns:
        tuple: (summary, highlights, action_items)
    """
    lines = reply.strip().split("\n")
    summary = ""
    highlights = []
    action_items = []
    
    current_section = None
    
    for line in lines:
        line = line.strip()
        
        # 섹션 감지
        if "전체 요약" in line or "요약" in line[:10]:
            current_section = "summary"
            continue
        elif "하이라이트" in line or "핵심" in line:
            current_section = "highlights"
            continue
        elif "실천" in line or "행동" in line:
            current_section = "action"
            continue
        
        # 데이터 추출
        if current_section == "summary" and line and not line.startswith("#"):
            summary += line + " "
        
        elif current_section == "highlights":
            if line.startswith("-") or line.startswith("•"):
                highlights.append(line.lstrip("-•").strip())
        
        elif current_section == "action":
            if line and line[0].isdigit() and "." in line[:3]:
                # "1. 행동" 형식
                action_text = line.split(".", 1)[1].strip() if "." in line else line
                action_items.append(action_text)
    
    # 기본값 설정
    if not summary:
        summary = reply[:200]  # 응답의 처음 200자를 요약으로
    
    if not highlights:
        highlights = ["피드백 분석 완료"]
    
    if not action_items:
        action_items = []
    
    return summary.strip(), highlights[:5], action_items[:3]


def parse_planner(reply: str) -> Tuple[dict, List[str]]:
    """
    플래너 응답 파싱
    
    Args:
        reply: AI 생성 응답 텍스트
    
    Returns:
        tuple: (weekly_plan, tips)
    """
    tips = []
    weekly_plan = {}
    
    lines = reply.strip().split("\n")
    current_day = None
    
    # 요일 매핑
    day_mapping = {
        "월요일": "monday",
        "화요일": "tuesday",
        "수요일": "wednesday",
        "목요일": "thursday",
        "금요일": "friday",
        "토요일": "saturday",
        "일요일": "sunday"
    }
    
    for line in lines:
        line_stripped = line.strip()
        
        # 요일 감지
        for day_kr, day_en in day_mapping.items():
            if day_kr in line_stripped:
                current_day = day_en
                weekly_plan[current_day] = []
                break
        
        # 일정 추출 (현재 요일이 설정되어 있고, "-"로 시작하는 라인)
        if current_day and line_stripped.startswith("-"):
            weekly_plan[current_day].append(line_stripped.lstrip("-").strip())
        
        # 팁 추출
        if "팁" in line_stripped and line_stripped[0].isdigit():
            tip_text = line_stripped.split(".", 1)[1].strip() if "." in line_stripped else line_stripped
            tips.append(tip_text)
    
    # 기본값 설정
    if not tips:
        tips = ["매일 꾸준히 학습하세요"]
    
    return weekly_plan, tips[:5]
