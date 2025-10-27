# app/prometheus.py
import httpx
from app.config.config import settings
from app.schemas.promethus import PrometheusData
from fastapi import HTTPException

async def fetch_prometheus_data(query: str = settings.query) -> PrometheusData:

    print('query', query)
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{settings.prometheus_url}?query={query}")
        print('Response Status:', response.status_code)
        print('Response JSON:', response.json())
    
    if response.status_code != 200:
        raise HTTPException(status_code=response.status_code, detail="Failed to fetch data from Prometheus")
    
    try:

        response.raise_for_status()  # 요청 성공 여부 확인
        data = response.json().get("data", {})  # JSON 데이터에서 'data' 키 추출

        # 값들을 문자열로 변환
        for item in data.get("result", []):
            item["value"] = [str(v) for v in item["value"]]

        # Pydantic의 parse_obj 메서드를 사용하여 데이터 파싱
        prometheus_data = PrometheusData.parse_obj(data)
        return prometheus_data

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to parse Prometheus data: {e}")
    
    return data
