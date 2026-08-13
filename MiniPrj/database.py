from fastapi import Depends
from sqlalchemy import create_engine 
from sqlalchemy.orm import Session, sessionmaker, declarative_base
from typing import Annotated

URL_DATABASE = "mysql+pymysql://root:nam1238@127.0.0.1:3306/student_db"

engine = create_engine(URL_DATABASE)

SessionLocal = sessionmaker(autoflush=False,  autocommit = False, bind=engine)

Base = declarative_base()

def create_all_broad():
    Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try: 
        yield db
    finally:
        db.close()
        
database = Annotated[Session, Depends(get_db)]