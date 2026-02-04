"""
설스터디 AI API 서버
FastAPI 기반 백엔드 애플리케이션
"""
import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

from routers import ai_router


# 환경변수 로드
load_dotenv()

# 로깅 설정
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger("selstudy-ai")

# FastAPI 앱 생성
app = FastAPI(
    title="설스터디 AI API",
    description="수능 학습 도우미 AI 백엔드",
    version="1.0.0"
)

# CORS 설정 (프론트엔드 연동용)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 프로덕션에서는 특정 도메인만 허용
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 라우터 등록
app.include_router(ai_router)

# 루트 엔드포인트
@app.get("/")
async def root():
    """루트 엔드포인트"""
    return {
        "message": "설스터디 AI API 서버",
        "version": "1.0.0",
        "docs": "/docs",
        "health": "/api/ai/health"
    }


# 서버 시작 로그
@app.on_event("startup")
async def startup_event():
    logger.info("=" * 80)
    logger.info("설스터디 AI API 서버 시작")
    logger.info("=" * 80)
    logger.info("API 문서: http://localhost:8000/docs")
    logger.info("헬스체크: http://localhost:8000/api/ai/health")
    logger.info("=" * 80)


@app.on_event("shutdown")
async def shutdown_event():
    logger.info("설스터디 AI API 서버 종료")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
