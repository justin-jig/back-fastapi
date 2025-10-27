from logging.config import fileConfig
import os
from sqlalchemy import engine_from_config, pool
from alembic import context
from urllib.parse import quote_plus
from dotenv import load_dotenv

# .env 파일 로드 
load_dotenv()

# Alembic Config 객체, .ini 파일 내의 값들에 접근할 수 있습니다.
config = context.config

# Python 로깅 설정
if config.config_file_name is not None:
    fileConfig(config.config_file_name, encoding='utf-8')  # UTF-8 인코딩으로 설정

# SQLAlchemy 모델의 메타데이터 가져오기
from app.config.dbConfig import metadata  # 여기서 메타데이터를 가져옵니다.

# 'autogenerate' 지원을 위해 모델의 MetaData 객체를 추가하세요.
target_metadata = metadata

# 환경 변수에서 데이터베이스 URL 가져오기

#DATABASE_URL = f"{drivername}://{username}:{password}@{host}:{port}/{database}"
#config.set_main_option('sqlalchemy.url', DATABASE_URL)

def run_migrations_offline() -> None:
    """'오프라인' 모드에서 마이그레이션 실행.

    이는 URL만 사용하여 컨텍스트를 구성하며,
    여기서는 엔진이 필요하지 않습니다. 엔진 생성을 건너뛰면
    DBAPI도 사용할 필요가 없습니다.

    context.execute() 호출은 지정된 문자열을 
    스크립트 출력으로 출력합니다.
    """
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()

def run_migrations_online() -> None:
    """'온라인' 모드에서 마이그레이션 실행.

    이 시나리오에서는 엔진을 생성하고 컨텍스트와 연결을 연관지어야 합니다.
    """
    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata
        )

        with context.begin_transaction():
            context.run_migrations()

if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
