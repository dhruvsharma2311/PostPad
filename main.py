from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
from typing import Optional, List
from sqlalchemy.orm import Session
from sqlalchemy import select
from passlib.context import CryptContext
from database import Base,engine,Post_ORM, User_ORM, get_db
from pydantic_schemas import PostCreate,PostResponse, UserCreate, UserOutput
from utils import hash_password

# Create table
Base.metadata.create_all(engine)

# Telling the object which hashing algorithm to use here we - bcrypt
pwd_context = CryptContext(schemes=["bcrypt"], deprecated = "auto")

app = FastAPI()


# perform CRUD operations
#----------------------------------------------------------------------------
# GET - retrieve all my posts 
@app.get("/posts", response_model=List[PostResponse])
def get_posts(db : Session = Depends(get_db)):
    posts = db.scalars(select(Post_ORM)).all()
    return posts


# GET - retrieve just one specific post
@app.get("/posts/{id}", response_model=PostResponse)
def get_post(id: int, db : Session = Depends(get_db)):
    post = db.get(Post_ORM, id)
    if not post :
        raise HTTPException(status_code= 404 , detail= f"Post with id:{id} not found") 
    return post 



# POST - create a new post to database
# Get object --> Change its values --> Persist changes to database --> Return result
@app.post("/posts", response_model=PostResponse)
def create_posts(post : PostCreate, db : Session = Depends(get_db)):
    # 1. create new post
    new_post = Post_ORM( **post.model_dump()) # unpack the dictionary using **
    # it is same as below
    # new_post = Base.Post(title=post.title, content= post.content, published= content.published)
    # 2. add it to the database
    db.add(new_post)
    # 3. commit the changes
    db.commit() 
    # 4. retrieve the new post that we just created
    db.refresh(new_post)
    return new_post

 
 
# DELETE - remove a specific post       
@app.delete("/posts/{id}")
def delete_post(id : int, db : Session = Depends(get_db)):
    post = db.get(Post_ORM, id)
    if post == None:
        raise HTTPException(
            status_code=404,
            detail=f"Post with id:{id} does not exist"
        )
        
    db.delete(post)
    db.commit()
    return {"message": f"Post with id:{id} deleted successfully"}



# PUT - update the post 
@app.put("/posts/{id}", response_model=PostResponse)
def update_post(id : int , post : PostCreate, db : Session = Depends(get_db)):
    
    updated_post = db.get(Post_ORM, id)

    if updated_post is None:
        raise HTTPException(
            status_code=404,
            detail=f"Post with id:{id} does not exist"
        )

    updated_post.title = post.title
    updated_post.content = post.content
    updated_post.published = post.published
    updated_post.rating = post.rating

    db.commit()
    db.refresh(updated_post)
    return updated_post
  
# ----------------------- NEW USER ---------------------------------------------------------------
# Create a new user 
@app.post("/user", response_model=UserOutput)
def create_users(user : UserCreate, db : Session = Depends(get_db)):
    existing_user = db.scalar(
        select(User_ORM).where(
            (User_ORM.email == user.email)
        )
    )
    if existing_user:
        raise HTTPException(
            status_code=409,
            detail="Username or email already exists"
        )

    hashed_password = hash_password(user.password)
    # hash the password 
    hashed_password = pwd_context.hash(user.password)
    user.password = hashed_password
    # 1. create new user
    new_user = User_ORM( **user.model_dump())
    # 2. add it to the database
    db.add(new_user)
    # 3. commit the changes
    db.commit() 
    # 4. retrieve the new user that we just created
    db.refresh(new_user)
    return new_user

# get the user using its id
@app.get("/users/{id}", response_model=UserOutput)
def get_user( id:int, db : Session = Depends(get_db)):
    user = db.get(User_ORM, id)
    if not user :
        raise HTTPException(status_code= 404 , detail= f"User with id:{id} not found") 
    return user

# we could see that now we have many endpoints for users and posts in one file only
# therefore to make these endpoints more managable we would make routers separately
# for posts / users and then have a final main.py which would be managing them 