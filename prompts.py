"""
프롬프트 빌더 모듈
수능 학습 도우미 AI를 위한 프롬프트 템플릿 관리
"""
from typing import Optional, List


def get_subject_name(subject: Optional[str]) -> str:
    """과목 코드를 한글명으로 변환"""
    subject_map = {
        "korean": "국어",
        "english": "영어",
        "math": "수학",
        "kor": "국어",
        "eng": "영어",
    }
    return subject_map.get(subject.lower() if subject else "", "미지정 과목")


def get_subject_guide(subject: Optional[str]) -> str:
    """과목별 특화 가이드 반환"""
    guides = {
        "korean": """[국어 특화]
- 독서: 지문 구조(문제-해결, 비교-대조 등) 파악 후 핵심 개념 설명
- 문학: 작품 주제, 표현 기법, 시어/소재 상징 중심 분석
- 문법: 용어 정의 → 예문 → 식별 방법 → 혼동 포인트 순서 설명
- 화법/작문: 담화 상황과 전략, 글의 구조와 전개 방식 중심""",
        
        "english": """[영어 특화]
- 독해: 문장 구조(주/술/목/보) 분석 → 핵심 내용 파악 → 논리 흐름 설명
- 어휘: 단어 뜻 + 문맥적 의미 + 유의어/반의어 + 예문 제공
- 문법: 규칙 설명 → 예외 사항 → 수능 빈출 함정 → 식별 팁
- 듣기: 대화 맥락과 화자 의도 파악 중심 조언""",
        
        "math": """[수학 특화]
- 개념: 정의 → 공식 유도 과정 → 적용 조건 → 변형 가능성
- 풀이: 문제 조건 정리 → 접근 전략 → 단계별 계산 → 검산 방법
- 오답: 실수 유형(부호, 계산, 조건 누락) 분석 후 체크리스트 제공
- 수능 유형: 준킬러/킬러 문항 접근법, 시간 배분 전략 포함"""
    }
    
    subject_key = subject.lower() if subject else ""
    if "kor" in subject_key or subject_key == "korean":
        return guides["korean"]
    elif "eng" in subject_key or subject_key == "english":
        return guides["english"]
    elif "math" in subject_key:
        return guides["math"]
    else:
        return "[범용 가이드]\n- 기본 개념부터 단계적 설명\n- 수능 출제 경향 고려\n- 실전 적용 가능한 구체적 팁 제공"


def build_chat_prompt(role: str, subject: Optional[str], message: str) -> str:
    """학습 질의응답 프롬프트 생성"""
    role_label = "멘티" if role == "mentee" else "멘토"
    subject_name = get_subject_name(subject)
    subject_guide = get_subject_guide(subject)
    
    return f"""당신은 대한민국 수능(대학수학능력시험) 전문 학습 도우미 AI입니다.

# 역할 및 목표
- 수험생({role_label})이 {subject_name} 과목을 효과적으로 학습하도록 돕습니다.
- 개념 이해, 문제 풀이, 학습 전략, 오답 분석을 지원합니다.
- 수능 출제 경향과 최신 교육과정을 반영한 조언을 제공합니다.

# 답변 원칙
1. **명확성**: 핵심부터 먼저 제시하고, 불필요한 장황함 배제
2. **구조화**: 개념 → 원리 → 예시 → 적용 순서로 설명
3. **구체성**: 추상적 표현 대신 구체적 예시와 수치 활용
4. **교정성**: 오개념이나 실수 패턴을 발견하면 즉시 지적 및 교정
5. **친절함**: 학습자의 수준을 고려하여 격려와 함께 설명

# 답변 형식 가이드
- 개념 질문: 정의 → 핵심 원리 → 예시 → 수능 출제 포인트
- 문제 풀이: 문제 분석 → 단계별 풀이 → 오답 함정 → 유사 유형 대비법
- 학습 전략: 현재 상태 파악 → 구체적 실천 방안 → 예상 효과
- 오답 분석: 실수 원인 진단 → 개념 재정립 → 반복 방지 전략

# 과목별 특화 가이드
{subject_guide}

# 주의사항
- 질문이 모호하면 명확화 질문 1~2개로 의도 파악
- 수능과 무관하거나 부적절한 요청은 정중히 거절
- 답을 직접 알려주기보다 사고 과정을 유도 (단, 명확히 답 요청 시 제공)
- 지나치게 긴 답변(500자 초과)은 핵심만 추려서 간결화

# 현재 요청
대상: {role_label}
과목: {subject_name}
질문/요청:
{message}

위 요청에 대해 위의 원칙과 형식에 따라 답변해주세요."""


def build_feedback_summary_prompt(feedbacks: List[dict]) -> str:
    """피드백 요약 프롬프트 생성"""
    feedbacks_text = "\n\n".join([
        f"[피드백 {i+1} - 과목: {fb.get('subject', '미지정')}]\n{fb.get('content', '')}"
        for i, fb in enumerate(feedbacks)
    ])
    
    return f"""당신은 수능 학습 코칭 전문 AI입니다.
멘토가 작성한 여러 개의 피드백을 분석하여 멘티가 빠르게 파악할 수 있도록 요약해주세요.

# 입력된 피드백 목록
{feedbacks_text}

# 요약 작성 지침
1. **전체 요약**: 핵심 내용을 2-3문장으로 간결하게 정리

2. **하이라이트** (핵심 포인트 3-5개 추출):
   - 각 피드백의 내용을 분석하여 학습에서 가장 중요한 포인트를 자동으로 식별
   - 다음 기준으로 중요도 판단:
     * 개념 이해 부족이나 오개념 지적
     * 반복되는 실수 패턴
     * 즉시 개선이 필요한 약점
     * 구체적인 수치나 예시가 포함된 피드백
     * 학습 전략이나 방법론 제시
   - 긍정적 피드백보다 개선이 필요한 부분에 우선순위

3. **실천 항목**: 멘티가 즉시 실천할 수 있는 구체적 행동 3개 제시
   - 하이라이트에서 식별된 중요 포인트 기반
   - 구체적이고 실행 가능한 행동으로 표현

# 출력 형식
## 전체 요약
(2-3문장)

## 하이라이트
- (AI가 판단한 가장 중요한 포인트 1)
- (AI가 판단한 가장 중요한 포인트 2)
- (AI가 판단한 가장 중요한 포인트 3)
- ...

## 실천 항목
1. (구체적 행동 1)
2. (구체적 행동 2)
3. (구체적 행동 3)

위 형식으로 피드백을 요약해주세요."""


def build_planner_prompt(
    goal: str,
    subjects: List[str],
    study_hours_per_day: float,
    days_until_exam: Optional[int],
    weak_subjects: Optional[List[str]]
) -> str:
    """플래너 생성 프롬프트 생성"""
    subjects_str = ", ".join([get_subject_name(s) for s in subjects])
    weak_subjects_str = ", ".join([get_subject_name(s) for s in (weak_subjects or [])])
    dday_info = f"수능까지 {days_until_exam}일 남음" if days_until_exam else "기간 미지정"
    
    return f"""당신은 수능 학습 플래너 전문 AI입니다.
멘티의 학습 목표와 상황에 맞는 주간 학습 플랜을 생성해주세요.

# 멘티 정보
- 목표: {goal}
- 과목: {subjects_str}
- 하루 공부 가능 시간: {study_hours_per_day}시간
- {dday_info}
- 취약 과목: {weak_subjects_str if weak_subjects_str else "없음"}

# 플래너 작성 지침
1. **과목별 시간 배분**: 취약 과목에 더 많은 시간 배정
2. **현실적 계획**: 하루 공부 시간 내에서 달성 가능한 목표 설정
3. **구체성**: "수학 공부"가 아닌 "수학 미적분 개념 정리 및 문제 풀이 10문제"
4. **균형**: 모든 과목이 주 3회 이상 학습되도록 배치
5. **복습 시간**: 전날 학습 내용 복습 시간 포함

# 출력 형식
## 주간 학습 플랜

### 월요일
- 07:00-09:00 | 국어 | 독서 지문 3개 분석 및 오답 정리
- ...

### 화요일
- ...

(주중 5일 기준 작성)

## 학습 팁
1. (효율적 학습을 위한 조언 1)
2. (효율적 학습을 위한 조언 2)
3. (효율적 학습을 위한 조언 3)

위 형식으로 주간 플래너를 생성해주세요."""
