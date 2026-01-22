from .. import models, schemas, ouath2
from fastapi import  FastAPI , Response , status ,HTTPException , Depends, APIRouter
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List, Optional
from ..database import engine, sessionlocal,get_db


router=APIRouter(
    prefix="/posts",
    tags=['POSTS']
)


response_model=List[schemas.postout]
@router.get("/",response_model=List[schemas.postout] )
def  get_posts(db:Session=Depends(get_db), limit:int=10, skip:int =0, search:  str=""):
    # cursor.execute(""" select * from posts """)
    # posts=cursor.fetchall()
    # return{"data": posts}

    #posts=db.query(models.post).filter(models.post.id_user==current_user.id).all()  // if you want to get only posts of the current user
    
    query=db.query(models.post, func.count(models.votes.id_post).label("votes")).join(
         models.votes, models.post.id==models.votes.id_post, isouter=True
        ).group_by(models.post.id).all()
    return query


    


@router.get("/{id}", response_model=schemas.postout)
def get_post(id:int ,db:Session=Depends(get_db),  current_user:int=Depends(ouath2.get_current_user) ):
    # cursor.execute(""" select * from posts where id=%s """, (str(id)))
    # post1=cursor.fetchone()
    post=db.query(models.post, func.count(models.votes.id_post).label("votes")).join(
         models.votes, models.post.id==models.votes.id_post, isouter=True
        ).group_by(models.post.id).filter(models.post.id==id)
    print(post)
    #print(q)= select * from posts where id = %id 
    if not post.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND ,  
                            detail=f"post with {id} is not found")  
    return  post.first()


@router.post("/", status_code=status.HTTP_201_CREATED, response_model=schemas.responsepost)
def post_post(post:schemas.createpost, db:Session=Depends(get_db), current_user:int =Depends(ouath2.get_current_user)): #all the data in body be stored in payload var 
    # cursor.execute(""" insert into posts (title, content, published) values (%s, %s, %s) returning* """, (new.title, new.data, new.published))
    # conn.commit()
    # new_post=cursor.fetchone()
    # return{"message":new_post}
    print(current_user)
    new_post=models.post(id_user=current_user.id ,**post.dict()) #this part id_user=current_user.id will auto-send the id of the user logged in 
    db.add(new_post)
    db.commit()
    db.refresh(new_post) 
    return new_post 


@router.delete("/{id}" )
def delete_post(id:int, db:Session=Depends(get_db), current_user:int=Depends(ouath2.get_current_user)):
    # cursor.execute("""delete from posts where id=%s returning *""",(str(id)))
    # deleted_post=cursor.fetchone()
    # conn.commit()
    my_query=db.query(models.post).filter(models.post.id==id)
    post=my_query.first()
    if post==None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND ,
                            detail=f"post of id = {id} does not exist")
    #ken lid user =! current_id user matkhalihoush
    print(post.id)
    print(current_user.id)
    if post.id_user !=  current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,
                            detail=f"Not authorized to perform requested action")
    my_query.delete(synchronize_session=False)  #will delete our chosen post 
    db.commit()
    return {"result ": "succeseffully deleted"}


@router.put("/{id}", response_model=schemas.responsepost)
def update_post(id:int , post:schemas.updatepost, db:Session=Depends(get_db),current_user:int=Depends(ouath2.get_current_user)):
    # cursor.execute(""" update posts set title=%s, content=%s, published=%s where id=%s returning*""",
    #                (post.title, post.data, post.published, str(id)))
    # updated_post=cursor.fetchone()
    # print(updated_post)
    # conn.commit()
    post_query=db.query(models.post).filter(models.post.id==id)
    if post_query.first()==None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"post with id={id} doesn't exist")
    if post_query.first().id_user != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,
                            detail='Not authorized to perform requested action ')
    post_query.update(post.dict(),synchronize_session=False)
    db.commit()
    print(post_query.first())
    return  post_query.first()

