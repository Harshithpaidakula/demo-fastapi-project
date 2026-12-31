import os
from dotenv import load_dotenv

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

load_dotenv()


DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./test.db")

if DATABASE_URL.startswith("postgres://"):
    DATABASE_URL = DATABASE_URL.replace(
        "postgres://", "postgresql+psycopg2://", 1
    )
elif DATABASE_URL.startswith("postgresql://"):
    DATABASE_URL = DATABASE_URL.replace(
        "postgresql://", "postgresql+psycopg2://", 1
    )





# The engine is SQLAlchemy's central object for managing connectivity with a database.
engine = create_engine(DATABASE_URL)


# A SQLAlchemy session is an object through which we perform ORM database operations.
# ex : db.commit() , db.query(User)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)
# SessionLocal = sessionmaker(bind=engine)
# db = SessionLocal()

# SessionLocal — Factory for creating sessions.
# db — Actual session object used to perform operations.



# In our project, we want to represent database tables using Python classes.
# For example, during Phase 2, we will write something like:
# class User(Base):    
# __tablename__ = "users"
# By inheriting from Base, SQLAlchemy recognises and registers properly defined ORM models.
Base = declarative_base()

def create_tables():
    Base.metadata.create_all(bind=engine)
# for creating tables which are not tere 

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
