"""
서비스 모듈

비즈니스 로직과 외부 API 호출을 담당하는 서비스들을 관리합니다.
"""

# Gemini API 관련 함수들을 직접 import
from .gemini import (
    call_gemini_api,
    generate_response,
    get_model_name,
    check_api_key
)

# 공개 API 정의
__all__ = [
    "call_gemini_api",
    "generate_response", 
    "get_model_name",
    "check_api_key"
]

# 사용 예시:
# from services import generate_response
# reply = await generate_response("프롬프트")
