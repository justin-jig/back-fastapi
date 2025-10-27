# app/config.py
from pydantic_settings import BaseSettings
import os
import sqlalchemy

from dotenv import load_dotenv
from urllib.parse import quote_plus

# .env 파일 로드
load_dotenv()

# 환경 변수 읽기
drivername = os.getenv('DB_DRIVER')
username = os.getenv('DB_USER')
password = quote_plus(os.getenv('DB_PASSWROD'))
host = os.getenv('DB_HOST')
port = os.getenv('DB_PORT')
database = os.getenv('DATABASE')
print('password', password)
class Settings(BaseSettings):
    prometheus_url: str = "http://192.168.0.201:30090/api/v1/query"
    query: str = "up"  # Prometheus에서 조회할 메트릭 쿼리

    # PostgreSQL 설정 추가 
    #db_url: str = "postgresql://itclab:itclab1234!@@192.168.0.100:5432/kpms"
    #db_url: str = str(database_url)
    db_url:str = f"{drivername}://{username}:{password}@{host}:{port}/{database}"


    # class Config:
    #     env_file = ".env"  # 환경 변수를 .env 파일로부터 로드할 수 있도록 설정

settings = Settings()