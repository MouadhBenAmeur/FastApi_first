from fastapi import APIRouter, Depends, HTTPException, status
from .. import schemas, database, models, utils, ouath2
from sqlalchemy.orm import Session
from fastapi.security.oauth2 import OAuth2PasswordRequestForm
#this will give us a secure form of request the login data

router=APIRouter()

@router.post("/login")
def verif(loged_in_data:OAuth2PasswordRequestForm=Depends(), db:Session=Depends(database.get_db)): #depends means go for it to open the main var
    #loged_in_data will have 2 fields username and password and 
    #will be sent in  body --> form data
    state=db.query(models.user).filter(models.user.email==loged_in_data.username).first()
    #return state
    if not state:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail=f"user with email:  does not exist")
    if not utils.verify(loged_in_data.password, state.password):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="wrong infromation")
    
    access_token=ouath2.create_access_token(data= {"user_id": state.id}) #data= payload we can send what we want
    
    return {"access_token": access_token, "token_type": "bareer" }