from pydantic import BaseModel, EmailStr
from typing import Optional, Literal
from datetime import datetime

# --- POST SCHEMAS ----------------------------------------------------------

# Schema for posts - using pydantic 
class PostCreate(BaseModel):
    title : str
    content : str
    published : bool = True
    rating : Optional[int] = None
    
# pydantic model to validate response given to user
class PostResponse(BaseModel):
    id : int
    title: str
    content : str
    published: bool
    owner_id: int 

# model for output of the join table - giving the no.of votes 
class PostVote(BaseModel):
    post : PostResponse
    votes: int
    
    # for your pydantic model you need to add this config class 
    # it will tell your pydantic model to read the data even if it is not a dict 
    class Config:
           from_attributes = True
           
# class Config - it changes ORM model to pydantic model so we could validate response
    
    
# --- USER SCHEMAS ----------------------------------------------------------

# pydantic model to validate the request for user created
class UserCreate(BaseModel):
    email: EmailStr
    password: str 
    
# Used for validating returning user data safely (omits the password hash entirely) 
class UserOutput(BaseModel):
    id : int
    email: EmailStr
    created_at : datetime
    
    class Config:
           from_attributes = True
      
           
# model to validate credentials for login
class UserLogin(BaseModel):
    email: EmailStr
    password: str
   
    
# --- AUTHENTICATION SCHEMAS --------------------------------------------------------
 
# Validates the final login token payload sent back to the client
class Token(BaseModel):
    access_token : str
    token_type : str
    
# Validates the internal structure of the decoded JWT token payload
class TokenData(BaseModel):
    id : Optional[int] = None
    

# --- VOTE SCHEMAS ---------------------------------------------------------------------
class Vote(BaseModel):
    post_id : int
    direction: Literal[0, 1]  # Strictly allows only 0 (remove vote) or 1 (add vote)
    