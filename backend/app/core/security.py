from datetime import datetime, timedelta
from typing import Optional
from jose import jwt
from passlib.context import CryptContext

# --- CẤU HÌNH BẢO MẬT ---
# 1. Khóa bí mật (SECRET_KEY): Giống như con dấu riêng của công ty.
# Chỉ mình server biết. Lộ cái này là hacker tự đóng dấu giả được.
# (Tạm thời để thế này, sau này sẽ giấu vào file .env)
# XÓA mấy dòng cũ đi:
# SECRET_KEY = "tao-la-ai-engineer-pro-vip-pro"
# ALGORITHM = "HS256"

# THAY BẰNG dòng này:
from app.core.config import settings

SECRET_KEY = settings.SECRET_KEY
ALGORITHM = settings.ALGORITHM
ACCESS_TOKEN_EXPIRE_MINUTES = settings.ACCESS_TOKEN_EXPIRE_MINUTES


pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


# --- CÁC HÀM CŨ (HASH PASSWORD) ---
def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)


# --- HÀM MỚI: TẠO TOKEN (ĐÓNG DẤU) ---
def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()

    # Tính thời gian hết hạn
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)

    # Ghi thời gian hết hạn vào thông tin token ("exp")
    to_encode.update({"exp": expire})

    # Mã hóa cục dữ liệu này thành chuỗi JWT loằng ngoằng
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

    return encoded_jwt