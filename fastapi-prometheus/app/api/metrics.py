# api/pong.py
from fastapi import APIRouter

from app.config.define.promql import  pushNodeCpuUsage,test

from app.prometheus import fetch_prometheus_data
from app.schemas.promethus import PrometheusData 
from app.config.config import settings
from app.prometheus import fetch_prometheus_data


router = APIRouter()

@router.get("/metrics", response_model=PrometheusData)
async def get_metrics(query: str = settings.query):
    """
    Prometheus 메트릭을 FastAPI에서 제공하는 엔드포인트로 노출
    """
    return await fetch_prometheus_data(query=query)


@router.get("/nodeCpu", response_model=PrometheusData)
async def get_metrics2():
    """
    Prometheus 메트릭을 FastAPI에서 제공하는 엔드포인트로 노출
    """
    return await fetch_prometheus_data(query=str(test))