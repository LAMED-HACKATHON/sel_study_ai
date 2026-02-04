"""
Pydantic 모델 정의
API 요청/응답 스키마
"""
from typing import List, Optional
from pydantic import BaseModel, Field


# ============= 요청 모델 =============

class ChatRequest(BaseModel):
    """학습 질의응답 요청"""
    userId: Optional[str] = Field(None, description="사용자 ID (로깅용)")
    role: str = Field(default="mentee", description="역할: mentee 또는 mentor")
    subject: Optional[str] = Field(None, description="과목: korean, english, math 등")
    message: str = Field(..., description="실제 질문 내용")
    
    class Config:
        json_schema_extra = {
            "example": {
                "userId": "user_12345",
                "role": "mentee",
                "subject": "math",
                "message": "미분의 개념을 3줄로 설명해주세요."
            }
        }


class FeedbackSummaryRequest(BaseModel):
    """피드백 요약 요청"""
    userId: Optional[str] = Field(None, description="사용자 ID")
    feedbacks: List[dict] = Field(
        ...,
        description="피드백 배열: [{subject, content, important}, ...]"
    )
    
    class Config:
        json_schema_extra = {
            "example": {
                "userId": "user_12345",
                "feedbacks": [
                    {
                        "subject": "math",
                        "content": "미적분 개념이 부족합니다. 기본 공식부터 다시 정리하세요.",
                        "important": True
                    },
                    {
                        "subject": "english",
                        "content": "어휘력이 많이 향상되었습니다.",
                        "important": False
                    }
                ]
            }
        }


class PlannerGenerateRequest(BaseModel):
    """플래너 생성 요청"""
    userId: Optional[str] = Field(None, description="사용자 ID")
    goal: str = Field(..., description="학습 목표 (예: 수능 대비)")
    subjects: List[str] = Field(..., description="학습 과목 배열")
    studyHoursPerDay: float = Field(..., description="하루 공부 가능 시간")
    daysUntilExam: Optional[int] = Field(None, description="시험까지 남은 일수")
    weakSubjects: Optional[List[str]] = Field(None, description="취약 과목 배열")
    
    class Config:
        json_schema_extra = {
            "example": {
                "userId": "user_12345",
                "goal": "수능 대비 전 과목 균형 학습",
                "subjects": ["korean", "math", "english"],
                "studyHoursPerDay": 8.0,
                "daysUntilExam": 180,
                "weakSubjects": ["math"]
            }
        }


# ============= 응답 모델 =============

class ChatResponse(BaseModel):
    """학습 질의응답 응답"""
    reply: str = Field(..., description="AI 답변")
    model: str = Field(..., description="사용된 AI 모델")
    
    class Config:
        json_schema_extra = {
            "example": {
                "reply": "미분은 함수의 순간 변화율을 나타내는 개념입니다...",
                "model": "gemini-2.0-flash-exp"
            }
        }


class FeedbackSummaryResponse(BaseModel):
    """피드백 요약 응답"""
    summary: str = Field(..., description="전체 요약 (2-3문장)")
    highlights: List[str] = Field(..., description="핵심 포인트 (3-5개)")
    actionItems: List[str] = Field(..., description="실천 항목 (3개)")
    model: str = Field(..., description="사용된 AI 모델")
    
    class Config:
        json_schema_extra = {
            "example": {
                "summary": "수학 미적분 개념 보완이 필요하며, 영어는 양호합니다.",
                "highlights": [
                    "미적분 기본 공식 재정리 필요",
                    "영어 어휘력 향상 확인"
                ],
                "actionItems": [
                    "미적분 기본 공식 노트 정리",
                    "수학 문제집 4단원 10문제 풀이",
                    "매일 영어 단어 30개씩 복습"
                ],
                "model": "gemini-2.0-flash-exp"
            }
        }


class PlannerGenerateResponse(BaseModel):
    """플래너 생성 응답"""
    planner: str = Field(..., description="전체 플래너 텍스트")
    weeklyPlan: dict = Field(..., description="주간 계획 (구조화된 데이터)")
    tips: List[str] = Field(..., description="학습 팁 (최대 5개)")
    model: str = Field(..., description="사용된 AI 모델")
    
    class Config:
        json_schema_extra = {
            "example": {
                "planner": "## 주간 학습 플랜\n\n### 월요일\n- 07:00-09:00 | 수학 | ...",
                "weeklyPlan": {
                    "monday": ["07:00-09:00 | 수학 | 미적분 개념 정리"],
                    "tuesday": ["..."]
                },
                "tips": [
                    "취약 과목인 수학에 주 4회 이상 배정",
                    "매일 아침 전날 학습 내용 15분 복습"
                ],
                "model": "gemini-2.0-flash-exp"
            }
        }
