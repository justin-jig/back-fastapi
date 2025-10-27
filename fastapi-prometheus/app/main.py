
# FastAPI 설정
from fastapi import FastAPI, Depends
from app.config.config import settings

# 데이터베이스 설정
from app.config.dbConfig import db_startup, db_shutdown # 데이터베이스 설정에서 임포트

# 라우터 설정정
from app.api.test import router as test_router # 수정된 부분
from app.api.metrics import router as metrics_router  # 추가된 부분

# app 설정
app = FastAPI()

# 애플리케이션 시작 및 종료 이벤트
@app.on_event("startup")
async def startup_event():
   await db_startup()

@app.on_event("shutdown")
async def shutdown_event():
   await db_shutdown()


@app.get("/")
async def home():
    try:
        return {"message": "hi"}
    except Exception as e:
        return {"error": str(e)}
    
#/api 엔드포인트 추가
app.include_router(test_router, prefix="/api")
app.include_router(metrics_router, prefix="/api")
