
from app.db.base import Base
from sqlalchemy.orm import Session, relationship, Mapped,mapped_column
from sqlalchemy import String, DateTime, Integer, ForeignKey
from datetime import datetime

class Todo(Base):
    __tablename__ = "todos"
    id:Mapped[int]=mapped_column(Integer,primary_key=True)
    content:Mapped[str]=mapped_column(String,nullable=False)
    created_at:Mapped[datetime]=mapped_column(DateTime,nullable=False,default=datetime.utcnow())
    update_at:Mapped[datetime]=mapped_column(DateTime,onupdate=datetime.utcnow(),default=datetime.utcnow())
    user_id: Mapped[int] = mapped_column(Integer,ForeignKey("users.id"))

    user = relationship("User", back_populates="todos")