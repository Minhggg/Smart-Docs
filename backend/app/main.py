from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.database import create_db_and_tables
from app.api.routes import router
from app.core.config import settings

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("🚀 Server đang khởi động...")
    create_db_and_tables()
    yield
    print("🛑 Server đang tắt...")

# ---------------------------------------------------------
# BƯỚC 1: ĐẺ CON (Tạo biến 'app') - PHẢI NẰM TRÊN
# ---------------------------------------------------------
app = FastAPI(
    title=settings.PROJECT_NAME,
    lifespan=lifespan
)

# ---------------------------------------------------------
# BƯỚC 2: SAI CON ĐI LÀM (Cấu hình 'app') - PHẢI NẰM DƯỚI
# ---------------------------------------------------------
# Lúc này biến 'app' đã tồn tại ở dòng trên rồi, nên Python mới hiểu.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)

@app.get("/health")
def health_check():
    return {"status": "ok"}