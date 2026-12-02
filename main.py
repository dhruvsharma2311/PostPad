# why do we need schema ?
# 1 The client can send whatever data they want 
# 2 Its pain to get all the values from the body 
# 3 The data is not getting validated

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
from random import randrange

app = FastAPI()

# Schema for posts - using pydantic 
class Post(BaseModel):
    title : str
    content : str
    published : bool = True
    rating : Optional[int] = None
    
# memory storage right now array in future mysql
my_posts = [{"title":"post 1" , "content":"what is abcd", "id":1},
           {"title":"post 2" , "content":"How good you are", "id":2},
           {"title":"post 3" , "content":"favourite places", "id":3},
           {"title":"post 4" , "content":"best movies to watch", "id":4}]

# perform CRUD operations
#----------------------------------------------------------------------------
# GET - retrieve all my posts 
@app.get("/posts")
def get_posts():
    return {"data" : my_posts}

# function to find the post of given id 
def find_post(id):
    for p in my_posts:
        if p["id"] == id:
            return p

# GET - retrieve just one specific post
@app.get("/posts/{id}")
def get_post(id : int):
    post = find_post(id) 
    if not post :
        raise HTTPException(status_code= 404 , detail= f"Post with id:{id} not found") 
    return {"post_detail" : post }


# POST - create a new post to my_posts
@app.post("/posts")
def create_posts(post : Post):
    # change a Pydantic model into a Python dictionary
    post_dict = post.model_dump()
    post_dict["id"] = randrange(0,100000)
    # append it to memory
    my_posts.append(post_dict)
    return {"data" : my_posts}


# function to find the index of a specific post with given id in my_posts
def find_index_post(id):
    for i, p in enumerate(my_posts):
        if p["id"] == id:
            print(i)
            return i
 
# DELETE - remove a specific post       
@app.delete("/posts/{id}")
def delete_post(id : int):
    # find index of this specific id in my_posts 
    index = find_index_post(id)
    if index == None:
        raise HTTPException(status_code= 404 ,detail=f"post with id:{id} does not exist")
    
    # pop it from the storage
    my_posts.pop(index)
    return {"message" : f"post with id:{id} deleted succesfully "}


# PUT - update the post 
@app.put("/posts/{id}")
def update_post(id : int , post : Post):
    index = find_index_post(id)
    if index == None:
        raise HTTPException(status_code= 404 ,detail=f"post with id:{id} does not exist")
    
    # updating the complete post 
    post_dict = post.model_dump()
    post_dict["id"] = id
    my_posts[index] = post_dict
    return{"message" : f"post with id:{id} updated successfully"}
    

