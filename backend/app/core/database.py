from sqlmodel import SQLModel, create_engine, Session
from app.core.config import settings

sqlite_prefix = "sqlite"

if settings.DATABASE_URL.startswith(sqlite_prefix):
    # SQLite cần connect_args
    connect_args = {"check_same_thread": False}
else:
    # Postgres / MySQL / MariaDB → không cần connect_args
    connect_args = {}

engine = create_engine(settings.DATABASE_URL, echo=True, connect_args=connect_args)

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session
