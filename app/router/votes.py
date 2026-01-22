from .. import models, schemas, ouath2
from fastapi import  FastAPI , Response , status ,HTTPException , Depends, APIRouter
from sqlalchemy.orm import Session
from typing import List, Optional
from ..database import engine, sessionlocal,get_db


router=APIRouter(
    prefix="/vote",
    tags=['vote']
)

@router.post("/", status_code=status.HTTP_201_CREATED)
def post_vote(vote:schemas.vote, db:Session=Depends(get_db), current_user:int =Depends(ouath2.get_current_user)): #all the data in body be stored in payload var
    post=db.query(models.post).filter(models.post.id==vote.id_post).first()
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f'post with id : {vote.id_post} does not exist')
    vote_query= db.query(models.votes).filter(models.votes.id_user==current_user.id , 
                                            models.votes.id_post==vote.id_post)
    v=vote_query.first()
    if vote.vote_dir==1:
        if v:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT,
                                detail=f'user with id : {current_user.id} already voted for post with id :{vote.id_post}')
        print("mrgl")
        new_vote=models.votes(id_user=current_user.id ,
                              id_post=vote.id_post)
        db.add(new_vote)
        db.commit()
        return {"result": "successfully added"}
    else:
        if not v:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                                detail=f"vote doesn't exist")
        vote_query.delete(synchronize_session=False)
        db.commit()
        return {"result": "successfully deleted"}
    
   





    # print(current_user)
    # new_vote=models.votes(id_user=current_user.id ,id_post=vote.id_post) #this part id_user=current_user.id will auto-send the id of the user logged in 
    # if vote.vote_dir==1:
    #     db.add(new_vote)
    #     db.commit()
    #     db.refresh(new_vote) 
    #     return {"result", "added"}
    # if vote.vote_dir==0:
    #     db.query(models.votes).filter(models.votes.id_post==vote.id_post and models.votes.id_user==current_user.id).delete(synchronize_session=False)
    #     db.commit()
    #     return {"result", "deleted"}
    # else:
    #     raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST)
