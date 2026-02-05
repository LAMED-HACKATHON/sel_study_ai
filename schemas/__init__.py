"""
스키마 모듈

API 요청/응답 스키마(Pydantic 모델)를 관리합니다.
"""

# 모든 모델을 직접 import하여 외부에서 쉽게 접근
from .models import (
    # 요청 모델
    ChatRequest,
    FeedbackSummaryRequest,
    PlannerGenerateRequest,
    # 응답 모델
    ChatResponse,
    FeedbackSummaryResponse,
    PlannerGenerateResponse
)

# 공개 API 정의
__all__ = [
    "ChatRequest",
    "FeedbackSummaryRequest",
    "PlannerGenerateRequest",
    "ChatResponse",
    "FeedbackSummaryResponse",
    "PlannerGenerateResponse"
]

# 사용 예시:
# from schemas import ChatRequest, ChatResponse
