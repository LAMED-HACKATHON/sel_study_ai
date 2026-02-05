# 👋 여기서 시작하세요!

> 백엔드 개발자용 - 1분 요약

---

## ⚡ 30초 실행

```bash
cd hackaton/backend
pip install -r requirements.txt
uvicorn main:app --reload
```

**테스트:** http://localhost:8000/docs

---

## 📌 핵심 3가지

### 1. API는 3개
```
POST /api/ai/chat              - 질의응답
POST /api/ai/feedback-summary  - 피드백 요약 (핵심!)
POST /api/ai/planner           - 플래너 생성
GET  /api/ai/health            - 헬스체크
```

### 2. 피드백 요약에서 `important` 필드 제거됨 ⭐
**이전:**
```json
{"subject": "math", "content": "...", "important": true}
```

**현재:**
```json
{"subject": "math", "content": "..."}
// important 없음! AI가 자동 판단
```

### 3. 폴더 구조
```
backend/
├── main.py           - FastAPI 앱
├── prompts.py        - AI 프롬프트
├── routers/ai.py     - API 엔드포인트
├── services/gemini.py - Gemini API 호출
├── schemas/models.py - 요청/응답 모델
└── utils/parsers.py  - 응답 파싱
```

---

## 📚 상세 문서

1. **`README.md`** ⭐⭐⭐ - 메인 가이드 (여기 먼저!)
2. **`최종_실행_가이드.md`** - 실행 방법
3. **`변경사항_요약.md`** - important 제거 설명
4. **`백엔드_통합_가이드.md`** - 통합 방법

---

## 🧪 테스트

### Swagger UI (가장 쉬움!)
```
http://localhost:8000/docs
→ /api/ai/feedback-summary 클릭
→ Try it out 클릭
→ important 없이 요청
```

### 테스트 스크립트
```bash
python test_final.py
```

---

## ⚠️ 중요 변경사항

### 피드백 요약 요청 예시

```json
{
  "feedbacks": [
    {
      "subject": "math",
      "content": "미적분 부족. 체인 룰 실수 많음."
    }
  ]
}
```

**주의:** `important` 필드 **제거됨**!

### AI가 자동 판단
- 개념 부족 → 높은 우선순위
- 반복 실수 → 높은 우선순위
- 단순 격려 → 낮은 우선순위

---

## 🎯 체크리스트

- [ ] 서버 실행
- [ ] Swagger UI 접속
- [ ] 피드백 요약 테스트 (important 없이)
- [ ] 로그 확인 ("✅ Gemini 연결 성공")

---

**모든 준비 완료! 바로 시작하세요! 🚀**
