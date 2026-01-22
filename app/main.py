from random import randrange
from fastapi import  FastAPI
from . import models
from .database import engine
from .router import posts, users, auth, votes

from fastapi.middleware.cors import CORSMiddleware



models.Base.metadata.create_all(bind=engine)

app = FastAPI()  #app est votre api (toute la maison)
origins=["https://www.youtube.com"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(posts.router) #each httprequest is gonna go to router than posts than looks for a 
app.include_router(users.router)
app.include_router(votes.router)

@app.get("/")
def hello():
    return{"hello": "world"}














