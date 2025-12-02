import os
from dotenv import load_dotenv

# 1. Load các biến từ file .env vào bộ nhớ
load_dotenv()

# 2. Lấy giá trị ra (Nếu không tìm thấy thì lấy mặc định)
class Settings:
    PROJECT_NAME: str = "SmartDocs API"
    SECRET_KEY: str = os.getenv("SECRET_KEY", "mac-dinh-neu-khong-co-env")
    ALGORITHM: str = os.getenv("ALGORITHM", "HS256")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", 30))
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///database.db")

settings = Settings()