from databases import Database # 비동기 데이터베이스 연결을 처리하는 라이브러리
from sqlalchemy import create_engine, MetaData  # 데이터베이스와의 연결을 생성하는 함수, 데이터베이스 테이블 구조와 관련된 정보를 관리.
from sqlalchemy.ext.declarative import declarative_base # ORM 클래스를 정의하기 위한 기본 클래스를 생성
from sqlalchemy.orm import sessionmaker # 데이터베이스 세션을 생성하여 쿼리 및 트랜잭션을 처리.

from app.config.config import settings  # 설정 파일에서 데이터베이스 URL을 가져옵니다.
import logging  # 로그
import asyncpg  # 비동기 PostgreSQL 데이터베이스 드라이버

# 데이터베이스 연결 URL을 settings에서 가져옵니다.
DATABASE_URL = settings.db_url

# asyncpg를 사용하여 비동기 데이터베이스 연결 객체 생성
database = Database(DATABASE_URL)

# SQLAlchemy 메타데이터 및 모델베이스 설정
metadata = MetaData()  # 데이터베이스의 메타데이터 정보를 담고 있는 객체
Base = declarative_base(metadata=metadata)  # 기본 베이스 클래스 생성, 모든 모델은 이 클래스를 상속해야 합니다.

# SQLAlchemy 엔진과 세션 로컬 설정
engine = create_engine(DATABASE_URL)  # SQLAlchemy 엔진은 데이터베이스와의 실제 연결을 관리합니다.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)  # 세션을 생성하는 팩토리, 커밋과 플러시 자동화를 방지
session = SessionLocal()  # 세션을 인스턴스화하여 사용

logger = logging.getLogger(__name__)  # 로깅을 위한 객체 생성

# 데이터베이스 초기화 함수
def init_db():
    """
    데이터베이스 테이블을 초기화하는 함수입니다.
    - 모델을 임포트하고 데이터베이스에 테이블을 생성합니다.
    - 데이터베이스가 초기화되면 모델에 정의된 테이블들이 생성됩니다.
    """
    import app.models.tempNodeList  # 모델을 임포트합니다. 테이블이 없으면 이 시점에서 모델을 가져와야 합니다.
    Base.metadata.create_all(bind=engine)  # 데이터베이스에서 테이블을 생성하는 명령어입니다.

# 비동기 데이터베이스 연결 테스트 함수
async def test_connection():
    """
    비동기적으로 PostgreSQL 데이터베이스 연결을 테스트합니다.
    - 데이터베이스 URL을 통해 연결을 시도하고, 연결 성공 여부를 출력합니다.
    """
    try:
        # asyncpg를 사용하여 비동기적으로 연결을 시도합니다.
        conn = await asyncpg.connect(dsn=DATABASE_URL)
        print("Database connected successfully!")  # 연결 성공 메시지 출력
        await conn.close()  # 연결을 종료합니다.
    except Exception as e:
        print(f"Connection failed: {e}")  # 연결 실패 시 에러 메시지 출력

# 애플리케이션 시작 시 데이터베이스 연결 및 초기화 함수
async def db_startup():
    """
    데이터베이스 연결을 설정하고 초기화하는 함수입니다.
    - 앱이 시작될 때 호출됩니다.
    - 데이터베이스 연결 테스트 후 테이블을 초기화합니다.
    """
    try:
        logger.info("데이터베이스 연결 시도 중...")  # 데이터베이스 연결 시도 로그
        await test_connection()  # 데이터베이스 연결을 비동기적으로 테스트합니다.
        init_db()  # 테이블을 초기화하는 동기 함수
        logger.info("데이터베이스 연결 성공")  # 성공적으로 연결되면 성공 메시지 출력
    except Exception as e:
        logger.error(f"데이터베이스 연결 실패: {str(e)}")  # 연결 실패 시 에러 로그
        return {"error": str(e)}  # 실패 시 에러 메시지를 반환

# 애플리케이션 종료 시 데이터베이스 연결 해제 함수
async def db_shutdown():
    """
    데이터베이스 연결을 종료하는 함수입니다.
    - 앱이 종료될 때 호출됩니다.
    - 데이터베이스 연결을 종료하고 로그를 기록합니다.
    """
    try:
        logger.info("데이터베이스 연결 해제 시도 중...")  # 연결 해제 시도 로그
        await database.disconnect()  # 비동기적으로 데이터베이스 연결을 종료합니다.
        logger.info("데이터베이스 연결 해제 성공")  # 연결 해제 성공 로그
    except Exception as e:
        logger.error(f"데이터베이스 연결 해제 실패: {str(e)}")  # 연결 해제 실패 시 에러 로그
        return {"error": str(e)}  # 실패 시 에러 메시지를 반환
