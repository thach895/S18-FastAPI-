from fastapi import FastAPI

from database import Base, engine
from routers import router

# Tạo bảng trong database
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Workshop Management API",
    version="1.0.0"
)

# Đăng ký router
app.include_router(router)


@app.get("/")
def home():
    return {
        "message": "Welcome to Workshop Management API"
    }