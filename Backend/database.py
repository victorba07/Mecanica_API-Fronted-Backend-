from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import pymysql

# Configuración correcta con tu IP
SQLALCHEMY_DATABASE_URL = "mysql+pymysql://admin:12345@172.26.231.160:3306/taller_db"

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def connect_to_database():
    """Conecta a la base de datos MySQL usando pymysql"""
    return pymysql.connect(
        host="172.26.231.160",
        user="admin",
        password="12345",
        database="taller_db",
        port=3306,
        charset="utf8mb4",
        cursorclass=pymysql.cursors.DictCursor
    )