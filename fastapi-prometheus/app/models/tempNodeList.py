from sqlalchemy import Column, Integer, String, DateTime
from app.config.dbConfig import Base
from datetime import datetime

class TempNodeList(Base):
    __tablename__ = 'temp_node_list'
    id = Column(Integer, primary_key=True)
    namespace = Column(String)
    pod = Column(String)
    service = Column(String)
    temp = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow) # 새로운 컬럼 추가

