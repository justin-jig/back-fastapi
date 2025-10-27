from fastapi import APIRouter, Depends, HTTPException
from app.config.config import settings
from databases import Database
import sqlalchemy

router = APIRouter()

# 데이터베이스 객체를 반환하는 함수
async def get_database() -> Database:
    database = Database(settings.db_url)
    if not database.is_connected:
        await database.connect()
    return database

@router.get("/ping")
async def ping(database: Database = Depends(get_database)):
    """
    데이터베이스 연결을 확인하는 핑 엔드포인트
    """
    try:
        query = sqlalchemy.text("SELECT 1")  # 간단한 쿼리로 데이터베이스 연결 확인
        result = await database.execute(query)
        print('result', query)
        return {"message": "pong"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database connection failed: {str(e)}")
    finally:
        # 안전하게 데이터베이스 연결 종료
        if database.is_connected:
            await database.disconnect()
            
@router.get("/tables")
async def list_tables(database: Database = Depends(get_database)):
    """
    데이터베이스 테이블 목록을 조회하는 엔드포인트
    """
    try:
        query = """
        SELECT table_name
        FROM information_schema.tables
        WHERE table_schema = 'public'
        """
        result = await database.fetch_all(query=query)
        table_list = [row['table_name'] for row in result]
        return {"tables": table_list}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch table list: {str(e)}")
    finally:
        # 안전하게 데이터베이스 연결 종료
        if database.is_connected:
            await database.disconnect()

@router.get("/tempnodelist")
async def list_tables2(database: Database = Depends(get_database)):
    """
    데이터베이스 테이블 목록을 조회하는 엔드포인트
    """
    try:
        query = """
        SELECT *
        FROM temp_node_list
        """
        result = await database.fetch_all(query=query)
        print('result', result)
        table_list = [row['id'] for row in result]
        return {"tables": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch table list: {str(e)}")
    finally:
        # 안전하게 데이터베이스 연결 종료
        if database.is_connected:
            await database.disconnect()
