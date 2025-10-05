from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

db_url = "postgresql://postgres:Dasari2000%40@localhost:5432/FastAPI"

engine = create_engine(db_url,echo=True)
Base = declarative_base()



SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)