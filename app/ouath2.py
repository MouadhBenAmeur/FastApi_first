from jose import JWTError, jwt
from datetime import datetime, timedelta
from . import schemas, models
from fastapi import Depends, status, HTTPException
from fastapi.security import OAuth2PasswordBearer
from .database import engine, sessionlocal,get_db
from sqlalchemy.orm import Session
from .config import settings



oauth2_scheme=OAuth2PasswordBearer(tokenUrl="login") 
#on veut dire que le token viendre depuis le header authorization
#et sous la forme Bearer Token
#et ce token est obtenu depuis l'endpoint /login


#secret_key
#algorithm
#expiration_time


SECRET_KEY=settings.secret_key
ALGORITHM=settings.algorithm
ACCESS_TOKEN_EXPIRE_MINUTES=settings.access_token_expire_minutes

def create_access_token(data: dict):
    to_encode=data.copy()  #to save the sdata before editing
    
    expire=datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})  #{"hdhdhd";"jfjj","exp":expire}
    
    encoded_pwt=jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM ) #this makes our signature
    return encoded_pwt
#cette fonction a créer le token 

#still didn't get it!!! 7:25 in the video
def verify_access_token(token:str,  credentials_exception):
    try:
        payload= jwt.decode(token, SECRET_KEY, algorithms=ALGORITHM)
        id: str= payload.get("user_id") #va extracter l'id du l'on a envoyer dans la variable data
        if id is None:
            raise credentials_exception
        tokendata= schemas.tokendata(id=str(id))
    except JWTError:
        raise credentials_exception
    return tokendata
#cette fonction verifie que le token est vraie

def get_current_user(token:str = Depends(oauth2_scheme), db:Session= Depends(get_db)): #on va stocker le token dans le variable token
    credentials_exception=HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                                        detail=f"could not validate credentials",
                                        headers={"WWW-Authenticate": "Bearer"})
    tokendata= verify_access_token(token, credentials_exception) 
    user=db.query(models.user).filter(models.user.id==tokendata.id).first()
    return user
#cette fonction va verifier que le current_user a un token valide
#sinon une execption
    

# AFTER THIS FILE WHEN YOU MENTION 'user_id:int=Depends(ouath2.get_current_user)' in any of your function it will need the token to give access