"""
Gemini API 호출 서비스
"""
import asyncio
import logging
import os
from typing import Optional

import httpx
from fastapi import HTTPException


# 환경변수 로드
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.0-flash-exp")
GEMINI_TIMEOUT = float(os.getenv("GEMINI_TIMEOUT", "20"))
GEMINI_MAX_RETRIES = int(os.getenv("GEMINI_MAX_RETRIES", "2"))
GEMINI_RETRY_BACKOFF = float(os.getenv("GEMINI_RETRY_BACKOFF", "0.8"))
GEMINI_URL = (
    f"https://generativelanguage.googleapis.com/v1beta/models/"
    f"{GEMINI_MODEL}:generateContent"
)

# 로거 설정
logger = logging.getLogger("selstudy-ai")


def check_api_key() -> None:
    """API 키 확인"""
    if not GEMINI_API_KEY:
        logger.error("❌ GEMINI_API_KEY가 설정되지 않았습니다!")
        raise HTTPException(
            status_code=500,
            detail="GEMINI_API_KEY not set. Please check environment variables."
        )


async def call_gemini_api(payload: dict, user_id: Optional[str] = None) -> dict:
    """
    Gemini API 호출 (재시도 로직 포함)
    
    Args:
        payload: Gemini API 요청 페이로드
        user_id: 사용자 ID (로깅용)
    
    Returns:
        dict: Gemini API 응답
    
    Raises:
        HTTPException: API 호출 실패 시
    """
    check_api_key()
    
    last_error = None
    retry_statuses = {429, 500, 502, 503, 504}
    
    for attempt in range(GEMINI_MAX_RETRIES + 1):
        try:
            async with httpx.AsyncClient(timeout=GEMINI_TIMEOUT) as client:
                response = await client.post(
                    GEMINI_URL,
                    params={"key": GEMINI_API_KEY},
                    json=payload
                )
            
            # 성공
            if response.status_code == 200:
                data = response.json()
                
                # 연결 성공 로그
                if attempt == 0:
                    logger.info("✅ Gemini 연결 성공")
                
                # 토큰 사용량 로깅
                usage = data.get("usageMetadata", {})
                if usage:
                    log_usage(usage, user_id)
                
                return data
            
            # 재시도 가능한 에러
            if response.status_code in retry_statuses:
                last_error = f"status={response.status_code} body={response.text}"
                logger.warning(
                    f"⚠️ Gemini API 재시도 {attempt + 1}/{GEMINI_MAX_RETRIES}: {last_error}"
                )
            else:
                # 재시도 불가능한 에러
                logger.error(f"❌ Gemini API 에러: {response.text}")
                raise HTTPException(
                    status_code=502,
                    detail=f"Gemini API error: {response.text}"
                )
        
        except httpx.RequestError as exc:
            last_error = f"request_error={exc}"
            logger.warning(f"⚠️ 네트워크 에러 (재시도 {attempt + 1}): {exc}")
        
        # 재시도 대기
        if attempt < GEMINI_MAX_RETRIES:
            wait_time = GEMINI_RETRY_BACKOFF * (2 ** attempt)
            await asyncio.sleep(wait_time)
    
    # 모든 재시도 실패
    logger.error(f"❌ Gemini API 최종 실패: {last_error}")
    raise HTTPException(
        status_code=502,
        detail=f"Gemini API failed after {GEMINI_MAX_RETRIES} retries: {last_error}"
    )


def log_usage(usage: dict, user_id: Optional[str]) -> None:
    """토큰 사용량 로깅"""
    if not usage:
        return
    
    prompt_tokens = usage.get("promptTokenCount", 0) or 0
    output_tokens = usage.get("candidatesTokenCount", 0) or 0
    total_tokens = usage.get("totalTokenCount", prompt_tokens + output_tokens) or 0
    
    logger.info(
        f"📊 토큰 사용량 - userId={user_id} | "
        f"입력={prompt_tokens} | 출력={output_tokens} | 총={total_tokens}"
    )


async def generate_response(prompt: str, user_id: Optional[str] = None) -> str:
    """
    Gemini API를 호출하여 응답 생성
    
    Args:
        prompt: 프롬프트 텍스트
        user_id: 사용자 ID (로깅용)
    
    Returns:
        str: AI 생성 답변
    
    Raises:
        HTTPException: API 호출 실패 또는 응답 파싱 실패 시
    """
    payload = {
        "contents": [
            {
                "parts": [
                    {"text": prompt}
                ]
            }
        ]
    }
    
    try:
        data = await call_gemini_api(payload, user_id)
        reply = data["candidates"][0]["content"]["parts"][0]["text"]
        return reply.strip()
    
    except (KeyError, IndexError, TypeError) as e:
        logger.error(f"❌ Gemini 응답 파싱 실패: {e}")
        raise HTTPException(
            status_code=502,
            detail="Invalid Gemini API response format"
        )


def get_model_name() -> str:
    """현재 사용 중인 모델 이름 반환"""
    return GEMINI_MODEL
