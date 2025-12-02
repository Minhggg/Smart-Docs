from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from app.core.database import get_session
from app.models.user import User
from app.core.security import get_password_hash



# Tạo một cái Router (như một nhánh quản lý riêng)
router = APIRouter()
### Đăng Kí
@router.post("/register")
def register_user(user_data: User, session: Session = Depends(get_session)):
    statement = select(User).where(User.email == user_data.email)
    existing_user = session.exec(statement).first()

    if existing_user:
        raise HTTPException(status_code=400, detail="Email này đã có người dùng rồi!")

    # 2. MÃ HÓA MẬT KHẨU (Thay đổi ở đây!)
    hashed_pwd = get_password_hash(user_data.password)
    user_data.password = hashed_pwd

    session.add(user_data)
    session.commit()
    session.refresh(user_data)
    return {"message": "Đăng ký thành công!", "user_id": user_data.id, "email": user_data.email}


### Đăng Nhập
from pydantic import BaseModel
from app.core.security import verify_password, create_access_token
from datetime import timedelta


# Tạo cái khuôn nhận dữ liệu Login (Chỉ cần email, pass)
class LoginRequest(BaseModel):
    email: str
    password: str


# API Đăng Nhập
@router.post("/login")
def login(data: LoginRequest, session: Session = Depends(get_session)):
    # 1. Tìm user trong DB
    statement = select(User).where(User.email == data.email)
    user = session.exec(statement).first()

    # 2. Nếu không có user HOẶC mật khẩu sai -> Đuổi về
    if not user or not verify_password(data.password, user.password):
        raise HTTPException(status_code=400, detail="Email hoặc mật khẩu sai rồi cưng!")

    # 3. Nếu đúng -> Tạo Token
    access_token_expires = timedelta(minutes=30)
    access_token = create_access_token(
        data={"sub": user.email},  # "sub" là chuẩn JWT, chứa định danh user
        expires_delta=access_token_expires
    )

    # 4. Trả Token về
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "msg": "Đăng nhập thành công! Copy cái token này đi làm việc khác."
    }

### Kiểm Tra Thông Tin User ###
from app.api.deps import get_current_user

@router.get("/users/me")
def read_users_me(current_user: User = Depends(get_current_user)):
    return {
        "msg": "Chào mừng VIP!",
        "email": current_user.email,
        "id": current_user.id,
        "full_name": current_user.full_name
    }


### File Upload ###
import shutil
import uuid
from pathlib import Path
from fastapi import File, UploadFile
from app.models.document import Document

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)  # Tự tạo folder uploads nếu chưa có


@router.post("/upload")
def upload_file(
        file: UploadFile = File(...),
        current_user: User = Depends(get_current_user),  # Bắt buộc phải đăng nhập mới được up
        session: Session = Depends(get_session)
):
    # 1. Validate: Chỉ nhận file PDF (Để sau này AI đọc cho dễ)
    if file.content_type != "application/pdf":
        raise HTTPException(status_code=400, detail="Chỉ chấp nhận file PDF thôi đại ca!")

    # 2. Đổi tên file để tránh trùng lặp
    # Ví dụ: file gốc "cv.pdf" -> lưu thành "uuid-ngau-nhien.pdf"
    # Tại sao? Để nếu 2 người cùng up file "cv.pdf" thì không bị ghi đè lên nhau.
    file_extension = file.filename.split(".")[-1]
    new_filename = f"{uuid.uuid4()}.{file_extension}"
    file_path = UPLOAD_DIR / new_filename

    # 3. Lưu file xuống ổ cứng (Copy từ RAM -> Disk)
    with file_path.open("wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # 4. Lưu thông tin vào Database
    file_size = file_path.stat().st_size  # Lấy kích thước file

    new_doc = Document(
        filename=file.filename,
        file_path=str(file_path),
        file_size=file_size,
        user_id=current_user.id  # Gắn chủ sở hữu là người đang login
    )

    session.add(new_doc)
    session.commit()
    session.refresh(new_doc)

    return {"msg": "Upload ngon lành!", "doc_id": new_doc.id, "filename": new_doc.filename}