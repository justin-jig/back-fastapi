# app/models.py
from pydantic import BaseModel
from typing import List, Optional

class PrometheusResult(BaseModel):
    metric: dict
    value: List[str]

class PrometheusResponse(BaseModel):
    status: str
    data: dict

class PrometheusData(BaseModel):
    resultType: str
    result: List[PrometheusResult]
