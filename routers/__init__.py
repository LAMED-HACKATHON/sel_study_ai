"""
라우터 모듈

API 엔드포인트를 정의하는 FastAPI 라우터들을 관리합니다.
"""

# ai 라우터를 직접 import하여 외부에서 쉽게 접근 가능하게 함
from .ai import router as ai_router

# 이 패키지에서 공개적으로 사용 가능한 것들을 명시
# from routers import * 했을 때 이것들만 import됨
__all__ = ["ai_router"]

# 사용 예시:
# from routers import ai_router
# app.include_router(ai_router)
