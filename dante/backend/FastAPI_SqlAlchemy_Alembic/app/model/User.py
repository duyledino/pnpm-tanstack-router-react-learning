from sqlalchemy import Integer,String
from sqlalchemy.orm import relationship, Mapped, mapped_column
from app.db.base import Base

class User(Base):
    __tablename__ = 'users'
    id:Mapped[int] = mapped_column(Integer, primary_key=True)
    username:Mapped[str]=mapped_column(String,unique=True,index=True,nullable=False)
    password:Mapped[str]=mapped_column(String)

    todos = relationship("Todo", back_populates="user")