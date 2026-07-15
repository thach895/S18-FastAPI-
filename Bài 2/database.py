from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Chuỗi kết nối MySQL
DATABASE_URL = "mysql+pymysql://root:123456@localhost:3306/workshop_management_db"

# Tạo Engine
engine = create_engine(
    DATABASE_URL,
    echo=True
)

# Tạo Session
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Base để các model kế thừa
Base = declarative_base()


# Dependency dùng trong FastAPI
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()