"""
AI 관련 API 엔드포인트
"""
import logging
from fastapi import APIRouter, HTTPException

from models import (
    ChatRequest, ChatResponse,
    FeedbackSummaryRequest, FeedbackSummaryResponse,
    PlannerGenerateRequest, PlannerGenerateResponse
)
from services.gemini import generate_response, get_model_name
from prompts import build_chat_prompt, build_feedback_summary_prompt, build_planner_prompt
from utils.parsers import parse_feedback_summary, parse_planner


router = APIRouter(prefix="/api/ai", tags=["AI"])
logger = logging.getLogger("selstudy-ai")


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest) -> ChatResponse:
    """
    학습 질의응답
    
    - 멘티/멘토의 학습 관련 질문에 답변
    - 수능 국영수 특화 프롬프트 적용
    """
    try:
        logger.info(f"💬 질의응답 요청 - userId={request.userId}, subject={request.subject}")
        
        # 프롬프트 생성
        prompt = build_chat_prompt(request.role, request.subject, request.message)
        
        # Gemini API 호출
        reply = await generate_response(prompt, request.userId)
        
        logger.info(f"✅ 질의응답 성공 - 답변 길이: {len(reply)}자")
        
        return ChatResponse(
            reply=reply,
            model=get_model_name()
        )
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"❌ 질의응답 실패: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/feedback-summary", response_model=FeedbackSummaryResponse)
async def feedback_summary(request: FeedbackSummaryRequest) -> FeedbackSummaryResponse:
    """
    피드백 요약
    
    - 여러 피드백을 핵심만 추출하여 요약
    - 중요 표시 항목 자동 강조
    - 실천 가능한 행동 항목 제시
    """
    try:
        logger.info(f"📋 피드백 요약 요청 - userId={request.userId}, 피드백 수={len(request.feedbacks)}")
        
        # 프롬프트 생성
        prompt = build_feedback_summary_prompt(request.feedbacks)
        
        # Gemini API 호출
        reply = await generate_response(prompt, request.userId)
        
        # 응답 파싱
        summary, highlights, action_items = parse_feedback_summary(reply)
        
        logger.info(
            f"✅ 피드백 요약 성공 - "
            f"하이라이트: {len(highlights)}개, 실천항목: {len(action_items)}개"
        )
        
        return FeedbackSummaryResponse(
            summary=summary,
            highlights=highlights,
            actionItems=action_items,
            model=get_model_name()
        )
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"❌ 피드백 요약 실패: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/planner", response_model=PlannerGenerateResponse)
async def planner_generate(request: PlannerGenerateRequest) -> PlannerGenerateResponse:
    """
    플래너 생성
    
    - 학습 목표/시간/과목 기반 최적 플랜 자동 생성
    - 취약 과목 집중 배치
    - 주간 플랜 + 학습 팁 제공
    """
    try:
        logger.info(
            f"📅 플래너 생성 요청 - userId={request.userId}, "
            f"과목={len(request.subjects)}개, 시간={request.studyHoursPerDay}h/day"
        )
        
        # 프롬프트 생성
        prompt = build_planner_prompt(
            request.goal,
            request.subjects,
            request.studyHoursPerDay,
            request.daysUntilExam,
            request.weakSubjects
        )
        
        # Gemini API 호출
        reply = await generate_response(prompt, request.userId)
        
        # 응답 파싱
        weekly_plan, tips = parse_planner(reply)
        
        logger.info(
            f"✅ 플래너 생성 성공 - "
            f"일정: {len(weekly_plan)}일, 팁: {len(tips)}개"
        )
        
        return PlannerGenerateResponse(
            planner=reply,
            weeklyPlan=weekly_plan,
            tips=tips,
            model=get_model_name()
        )
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"❌ 플래너 생성 실패: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/health")
async def health_check():
    """
    헬스체크 엔드포인트
    
    - API 서버 상태 확인
    - Gemini API 키 설정 여부 확인
    """
    import os
    
    api_key_set = bool(os.getenv("GEMINI_API_KEY"))
    
    return {
        "status": "healthy",
        "gemini_api_key_set": api_key_set,
        "model": get_model_name()
    }
