from sqlalchemy import Column, Integer, String, Boolean, TIMESTAMP, ForeignKey, text
from .database import Base
from sqlalchemy.orm import relationship


class post(Base):
    __tablename__ = "posts"

    id = Column(Integer, primary_key=True, nullable=False)
    title = Column(String, nullable=False)
    content = Column(String, nullable=False)
    published = Column(Boolean, server_default='TRUE')
    created_at=Column(TIMESTAMP(timezone=True), nullable=False, server_default=text('now()'))
    id_user=Column(Integer,ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    user=relationship("user")
class user(Base): 
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, nullable=False)
    email = Column(String, nullable=False, unique=True)
    password = Column(String(500), nullable=False)
    created_at=Column(TIMESTAMP(timezone=True), nullable=False, server_default=text('now()'))


class votes(Base):
    __tablename__ = "votes"

    id_user = Column(Integer,ForeignKey("users.id", ondelete="CASCADE"), primary_key=True,  nullable=False)
    id_post = Column(Integer,ForeignKey("posts.id", ondelete="CASCADE"), primary_key=True,  nullable=False)
    user=relationship("user")
    post=relationship("post")



   
    