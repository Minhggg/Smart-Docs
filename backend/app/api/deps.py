### CheckToken ###
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import jwt, JWTError
from sqlmodel import Session, select
from app.core.database import get_session
from app.core.security import SECRET_KEY, ALGORITHM
from app.models.user import User


# 1. Định nghĩa cách lấy token
# Nó bảo Swagger UI là: "Muốn có token thì gọi vào API /login nhé"
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")


# 2. Hàm Gác Cổng (Quan trọng nhất)
async def get_current_user(token: str = Depends(oauth2_scheme), session: Session = Depends(get_session)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Token lởm hoặc đã hết hạn!",
        headers={"WWW-Authenticate": "Bearer"},
    )

    try:
        # Giải mã Token
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        email: str = payload.get("sub")  # Lấy email từ trong token ra
        if email is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception

    # Tìm user trong DB dựa trên email vừa lấy được
    statement = select(User).where(User.email == email)
    user = session.exec(statement).first()

    if user is None:
        raise credentials_exception

    return user