# ORM (Object Relational Mapper)
# ORM is a layer of abstraction that sits between the database and us

# Why to use ORM ?
# allow us to switch between different databases (like mysql, postgress)
# migration of database is easy using albemic

# Working of ORM
# Instead of manually describing tables, we can define our tables as python models
# Queries can be made exclusively through python code. No sql necessary

# example of ORM is :- SQLModel built with sqlalchemy, pydantic

from sqlalchemy import create_engine, URL
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import DeclarativeBase,sessionmaker,Mapped, mapped_column
from sqlalchemy import Integer, String, Boolean, DateTime, text
from datetime import datetime
from config import settings
from sqlalchemy.orm import Session

""" 
1. Database URL
SQLALCHEMY_DATABASE_URL = URL.create(
    drivername="mysql+mysqlconnector",
    username="root",
    password="",
    host="localhost",
    port=3306,
    database="mysql_db"
)
"""

# 1. Dynamically build Database URL using Pydantic settings
SQLALCHEMY_DATABASE_URL = URL.create(
    drivername=settings.driver_name,
    username=settings.database_username,
    password=settings.database_password,
    host=settings.database_hostname,
    port=settings.database_port,
    database=settings.database_name
)

# Engine - is the central source of database connections and as a connection pool
# 2. Create engine
engine = create_engine(SQLALCHEMY_DATABASE_URL)

# 3. Create Session
SessionLocal = sessionmaker(autocommit= False, autoflush=False , bind=engine)

# 4. Create Base 
class Base(DeclarativeBase):
    pass

# 5. Create ORM model 
# Table 1 - posts
class Post_ORM(Base):
    __tablename__ = "posts"
    
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )
    title: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )
    content: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )
    published: Mapped[bool] = mapped_column(
        Boolean,
        default=True
    )
    rating: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True
    )
    created_at: Mapped[datetime] = mapped_column(
    DateTime,
    server_default=text("CURRENT_TIMESTAMP")
    )

   # if they don't already exist and if they exist it would not touch it (modify it)
   # 6. Create all tables in the MySQL database (if they don't exist yet)
    Base.metadata.create_all(engine)

# 7. Database dependency
def get_db():
    # gives us a SQLAlchemy Session.
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


    