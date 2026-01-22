from .. import models, schemas, utils
from fastapi import  FastAPI , Response , status ,HTTPException , Depends, APIRouter
from sqlalchemy.orm import Session 
from ..database import engine, sessionlocal, get_db
from sqlalchemy import func


router=APIRouter(
    prefix="/users",
    tags=['USERS']
)

@router.post("/",status_code=status.HTTP_201_CREATED, response_model=schemas.responseuser)
def create_user(user:schemas.usercreate, db:Session=Depends(get_db)):
    
    #hash the password --> user.password
    user.password=utils.hash(user.password)
    new_user=models.user(**user.dict())
    db.add(new_user)
    db.commit()
    db.refresh(new_user) 
    return new_user 


#@router.get("/{id}", response_model=schemas.responseuser)
@router.get("/{id}", response_model=schemas.usertest)
def get_user(id:int, db:Session=Depends(get_db)):
    #user=db.query(models.user).filter(models.user.id==id).first()

    test=db.query(models.user , func.count(models.post.id_user).label("posts")
                  ).join(models.post, models.user.id==models.post.id_user,isouter=True
                         ).filter(models.user.id==id).group_by(models.user.id)
    print(test)

    #  query=db.query(models.post, func.count(models.votes.id_post).label("votes")).join(
    #      models.votes, models.post.id==models.votes.id_post, isouter=True
    #     ).group_by(models.post.id).all()
    

    if not test.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"user with id = {id} is not found")
    return test.first()