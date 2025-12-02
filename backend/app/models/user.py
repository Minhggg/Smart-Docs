from typing import Optional
from sqlmodel import SQLModel, Field


# Đây là cái khuôn để tạo bảng 'user' trong database
class User(SQLModel, table=True):
    # id: Tự động nhảy số (1, 2, 3...), là khóa chính (primary key)
    id: Optional[int] = Field(default=None, primary_key=True)

    # index=True: Để sau này tìm kiếm theo email cho nhanh
    # unique=True: Không cho phép 2 người trùng email
    email: str = Field(index=True, unique=True)

    password: str  # Mật khẩu (Tạm thời lưu text thô, bài sau sẽ học mã hóa)
    full_name: Optional[str] = None
    is_active: bool = True