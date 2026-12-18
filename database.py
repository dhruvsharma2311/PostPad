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
from sqlalchemy.orm import DeclarativeBase,sessionmaker,Mapped, mapped_column, relationship
from sqlalchemy import Integer, String, Boolean, DateTime, text, ForeignKey
from datetime import datetime
from config import settings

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
    # 1. Establish Foreign Key link to the users table ( posts.owner_id → users.id )
    owner_id: Mapped[int] = mapped_column(
        #  ondelete="CASCADE" means If a user is deleted, MySQL automatically deletes posts referencing that user
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False
    )
    # 2. Relationship property to fetch the user object directly from a post
    # This lets you access all posts belonging to a user
    owner: Mapped["User_ORM"] = relationship(back_populates="posts")
    
    

# Table 2 - users
class User_ORM(Base):
    __tablename__ = "users"
    
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )
    email: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
        unique=True  # <-- Add this
    )
    password: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        server_default=text("CURRENT_TIMESTAMP")
    )
    # Relationship to automatically fetch all posts owned by this user
    posts: Mapped[list["Post_ORM"]] = relationship(back_populates="owner")

 
 
 
# Table 3 - Votes (Composite Primary Key prevents a user from liking the same post twice)
class Vote_ORM(Base):
    __tablename__ = "votes"

    user_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("users.id", ondelete="CASCADE"),
        primary_key=True
    )
    post_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("posts.id", ondelete="CASCADE"),
        primary_key=True
    )  
    
    # One distinction: your Vote_ORM currently has foreign keys but no ORM relationship() properties.
    # That's not incorrect. You only need to add relationships if you want 
    # convenient navigation between vote records, users and posts.
    # example : vote.user or vote.post which is not needed here 


# if they don't already exist and if they exist it would not touch it (modify it)
# 6. Create all tables in the MySQL database (if they don't exist yet)
Base.metadata.create_all(engine)
# dont use it as now because Alembic manages your database schema,
# you want schema changes to happen through migration files


# 7. Database dependency
def get_db():
    # gives us a SQLAlchemy Session.
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


    