from fastapi import FastAPI

from database import Base, engine
from routers import router

# Tạo các bảng trong database
Base.metadata.create_all(bind=engine)

# Khởi tạo ứng dụng FastAPI
app = FastAPI(
    title="Course Management API",
    version="1.0.0"
)

# Đăng ký Router
app.include_router(router)