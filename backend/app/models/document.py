from datetime import datetime
from typing import Optional
from sqlmodel import SQLModel, Field


class Document(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)

    filename: str  # Tên file gốc (ví dụ: cv_xin_viec.pdf)
    file_path: str  # Đường dẫn lưu trên server (uploads/cv_xin_viec.pdf)
    file_size: int  # Kích thước (byte)
    created_at: datetime = Field(default_factory=datetime.utcnow)  # Ngày giờ up

    # Quan trọng: Đánh dấu file này thuộc về user nào (Khóa ngoại)
    user_id: int = Field(foreign_key="user.id")