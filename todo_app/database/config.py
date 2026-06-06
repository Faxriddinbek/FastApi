from sqlalchemy import create_engine# bu db bilan ulanish yaratadi
from sqlalchemy.ext.declarative import declarative_base#barcha model(jadvallar) shundan voris oladi
from sqlalchemy.orm import sessionmaker# database bilan muloqot qilish sessiyasi
import os # bu file yo'lini topadi

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) # bu db yo;olini topish uchun
SQLALCHEMY_DATABASE_URL = f"sqlite:///{BASE_DIR}/sql.app.db"# db manzili

engine = create_engine(# engine => db bilan asosiy ulanish obyekti
        SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
"""autocommit=False => O'zgarishlar avtomatik saqlanmaydi biz qo'lda db.commit() qilishimiz kerak
autoflush=False  Query oldidan avtomatik flush bo'lmaydi
bind=engine Qaysi database bilan ishlashini ko'rsatadi
"""
Base = declarative_base()# barcha model shu Basedan meros oladi

def get_db():
    db = SessionLocal()# bu yangi sessiya ochadi
    try:
        yield db # routerga sesiyani beradi
    finally:
        db.close() # so'rov tugagach yop