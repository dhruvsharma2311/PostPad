from pydantic import BaseModel
from typing import Optional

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

    
    # for your pydantic model you need to add this config class 
    # it will tell your pydantic model to read the data even if it is not a dict 
    class Config:
           from_attributes = True
           
# class Config - it changes ORM model to pydantic model so we could validate response


# --- AUTHENTICATION SCHEMAS --------------------------------------------------------
 
# Validates the final login token payload sent back to the client
class Token(BaseModel):
    access_token : str
    token_type : str
    
# Validates the internal structure of the decoded JWT token payload
class TokenData(BaseModel):
    id : Optional[int] = None
 