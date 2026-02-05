# 설스터디 AI 백엔드

> 수능 학습 도우미 AI - FastAPI 기반 백엔드

---

## 🚀 빠른 시작 (3분)

### 1. 환경 설정

```bash
# 1) 폴더 이동
cd backend

# 2) 가상환경 생성 (선택)
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 3) 패키지 설치
pip install -r requirements.txt
```

### 2. 환경변수 설정

```bash
# .env 파일 생성
cp .env.example .env
```

`.env` 파일을 열어서 API 키 입력:
```
GEMINI_API_KEY=실제_API_키_여기에_입력
```

### 3. 서버 실행

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### 4. 테스트

브라우저에서 확인:
- API 문서: http://localhost:8000/docs
- 헬스체크: http://localhost:8000/api/ai/health

---

## 📁 폴더 구조

```
backend/
├── main.py                 # FastAPI 앱 진입점
├── models.py               # Pydantic 요청/응답 모델
├── prompts.py              # AI 프롬프트 빌더
├── routers/
│   └── ai.py               # AI 관련 엔드포인트
├── services/
│   └── gemini.py           # Gemini API 호출 로직
├── utils/
│   └── parsers.py          # AI 응답 파싱
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## 🔌 API 엔드포인트

### 1. 학습 질의응답

**요청:**
```http
POST /api/ai/chat
Content-Type: application/json

{
  "userId": "user_123",
  "role": "mentee",
  "subject": "math",
  "message": "미분 개념 설명해주세요"
}
```

**응답:**
```json
{
  "reply": "미분은 함수의 순간 변화율을...",
  "model": "gemini-2.0-flash-exp"
}
```

---

### 2. 피드백 요약 ⭐ AI가 자동으로 중요 포인트 판단

**요청:**
```http
POST /api/ai/feedback-summary
Content-Type: application/json

{
  "userId": "user_123",
  "feedbacks": [
    {
      "subject": "math",
      "content": "미적분 개념이 부족합니다. 특히 체인 룰 적용에서 실수가 많이 보입니다. 기본 공식부터 다시 정리하고, 문제집 3단원을 반복 풀이하세요."
    },
    {
      "subject": "english",
      "content": "어휘력이 지난주 대비 향상되었습니다. 동의어 문제 정답률이 70%에서 85%로 올랐어요."
    },
    {
      "subject": "korean",
      "content": "독서 지문 구조 파악이 약합니다. 문제-해결 구조를 중심으로 연습하세요."
    }
  ]
}
```

**주의:** `important` 필드는 **제거되었습니다**. AI가 피드백 내용을 자동으로 분석하여 중요 포인트를 판단합니다.

**응답:**
```json
{
  "summary": "수학 미적분 개념 보완 필요, 영어는 향상 중, 국어 독서 구조 파악 약함",
  "highlights": [
    "미적분 체인 룰 적용 실수 많음 (개선 필요)",
    "독서 지문 구조 파악 약함 (즉시 개선)",
    "영어 어휘력 70%→85% 향상 (긍정적)"
  ],
  "actionItems": [
    "수학 문제집 3단원 반복 풀이",
    "국어 지문 구조도 그리기",
    "영어 단어 복습 지속"
  ],
  "model": "gemini-2.0-flash-exp"
}
```

**AI가 자동으로 판단하는 기준:**
- 개념 이해 부족/오개념 → 높은 우선순위
- 반복 실수 패턴 → 높은 우선순위
- 구체적 수치/데이터 포함 → 중요 포인트
- 즉시 개선 필요 약점 → 하이라이트
- 단순 격려 → 낮은 우선순위

---

### 3. 플래너 생성

**요청:**
```http
POST /api/ai/planner
Content-Type: application/json

{
  "userId": "user_123",
  "goal": "수능 대비",
  "subjects": ["korean", "math", "english"],
  "studyHoursPerDay": 8.0,
  "daysUntilExam": 180,
  "weakSubjects": ["math"]
}
```

**응답:**
```json
{
  "planner": "## 주간 학습 플랜\n\n### 월요일\n...",
  "weeklyPlan": {
    "monday": ["07:00-09:00 | 수학 | ..."],
    "tuesday": ["..."]
  },
  "tips": ["팁1", "팁2"],
  "model": "gemini-2.0-flash-exp"
}
```

---

## 🔧 백엔드에 통합하는 방법

### Option 1: 라우터 추가 (추천)

기존 백엔드 프로젝트가 이미 있다면:

1. `routers/ai.py`, `services/gemini.py`, `prompts.py` 복사
2. 메인 파일에 라우터 추가:

```python
# 기존 backend/main.py
from routers import ai  # 추가

app.include_router(ai.router)  # 추가
```

### Option 2: 독립 실행

별도 서버로 실행:
```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

백엔드에서 호출:
```python
import httpx

response = await httpx.post(
    "http://localhost:8000/api/ai/chat",
    json={"message": "질문"}
)
```

---

## 🧪 테스트

### Swagger UI로 테스트
1. 서버 실행
2. http://localhost:8000/docs 접속
3. 각 엔드포인트 클릭해서 테스트

### curl로 테스트
```bash
curl -X POST "http://localhost:8000/api/ai/chat" \
  -H "Content-Type: application/json" \
  -d '{
    "role": "mentee",
    "subject": "math",
    "message": "미분이 뭔가요?"
  }'
```

### Python으로 테스트
```python
import httpx
import asyncio

async def test():
    async with httpx.AsyncClient() as client:
        response = await client.post(
            "http://localhost:8000/api/ai/chat",
            json={
                "role": "mentee",
                "subject": "math",
                "message": "미분 개념 설명해주세요"
            }
        )
        print(response.json())

asyncio.run(test())
```

---

## 📊 로그 확인

서버 실행 시 터미널에서 로그 확인:

```
2026-02-02 10:30:00 - selstudy-ai - INFO - ✅ Gemini 연결 성공
2026-02-02 10:30:01 - selstudy-ai - INFO - 💬 질의응답 요청 - userId=user123
2026-02-02 10:30:03 - selstudy-ai - INFO - 📊 토큰 사용량 - userId=user123 | 입력=320 | 출력=85
2026-02-02 10:30:03 - selstudy-ai - INFO - ✅ 질의응답 성공 - 답변 길이: 245자
```

---

## ⚠️ 주의사항

### 1. API 키 보안
- ❌ `.env` 파일을 git에 커밋하지 마세요
- ✅ `.env.example`만 커밋
- ✅ 프론트엔드에 API 키 노출 금지

### 2. CORS 설정
프로덕션에서는 특정 도메인만 허용:
```python
# main.py
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://your-frontend-domain.com"],  # 특정 도메인
    ...
)
```

### 3. 타임아웃
- Gemini API 기본 타임아웃: 20초
- 프론트/백엔드 타임아웃은 25초 이상 권장

---

## 🚀 배포 (Cloudtype)

### 1. 환경변수 설정
Cloudtype 대시보드에서 설정:
- `GEMINI_API_KEY`: 실제 API 키
- `GEMINI_MODEL`: gemini-2.0-flash-exp

### 2. 빌드/시작 명령어
```yaml
buildCommand: pip install -r requirements.txt
startCommand: uvicorn main:app --host 0.0.0.0 --port 8000
```

### 3. 포트
- 8000번 포트 사용

---

## 🔍 트러블슈팅

### "GEMINI_API_KEY not set" 에러
→ `.env` 파일에 API 키가 있는지 확인

### "Module not found" 에러
→ `pip install -r requirements.txt` 재실행

### "Connection refused" 에러
→ 서버가 실행 중인지 확인: `http://localhost:8000/api/ai/health`

### Gemini API 404 에러
→ `.env`의 `GEMINI_MODEL` 값 확인 (gemini-2.0-flash-exp 또는 gemini-1.5-flash)

---

## 💡 개발 팁

### 1. 프롬프트 수정
`prompts.py` 파일에서 프롬프트 수정 가능

### 2. 응답 파싱 수정
`utils/parsers.py`에서 파싱 로직 수정 가능

### 3. 새 엔드포인트 추가
`routers/ai.py`에 새 함수 추가

### 4. 로그 레벨 조정
```python
# main.py
logging.basicConfig(level=logging.DEBUG)  # 더 상세한 로그
```

---

## 📞 문의

- AI 코드 관련: [AI 개발자 연락처]
- 백엔드 통합: 이 README 참고 또는 문의

---

## 📚 추가 문서

- `../가이드/아키텍처_가이드.md` - 전체 아키텍처 설명
- `../가이드/백엔드_연동_가이드.md` - 상세 연동 방법
- `../가이드/API_JSON_구조_가이드.md` - JSON 구조 상세

---

**작성일**: 2026-02-02  
**버전**: 1.0.0  
**프로젝트**: 설스터디 해커톤
