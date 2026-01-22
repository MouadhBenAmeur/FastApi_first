from pydantic import BaseModel, EmailStr # for data validation
from datetime import datetime
from typing import Optional , Literal

class requestpost(BaseModel):  #Two required fields: title and content Automatic 
    title :str  #Serialization/Deserialization: Convert to/from JSON automatically 
    content :str #validation: Both must be strings 
    published: bool=True
  
class createpost(requestpost):
    pass
class updatepost(requestpost):
    pass
class responseuser(BaseModel):
    id:int
    email:EmailStr
    created_at: datetime  

class responsepost(requestpost): #heritée du classe requestpost pour eviter la repetition
    id:int
    created_at:datetime
    id_user: int
    user: responseuser
    class config:
        orm_mode = True
class usertest(BaseModel):
    user: responseuser
    posts: int

class postout(BaseModel):
    post: responsepost
    votes: int

class usercreate(BaseModel):
    email: EmailStr
    password: str



class loginrequest(BaseModel):
    email:EmailStr
    password:str


#still don't get it
class token(BaseModel):
    access_token: str
    token_type: str


class tokendata(BaseModel):
    id: Optional[str]= None

class vote(BaseModel):
    id_post: int
    vote_dir: Literal[0, 1] 


# class post(BaseModel):
#     title:str
#     content:str
#     published:bool
#     class config:
#         orm_mode = True
