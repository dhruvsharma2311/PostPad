from fastapi import FastAPI
from routers import post, user
# import middleware 
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Frontend origins allowed to communicate with this backend (all)
origins = ["*"]

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

# it will include all the routes / endpoints for post
app.include_router(post.router)
# it will include all the routes / endpoints for user
app.include_router(user.router)
