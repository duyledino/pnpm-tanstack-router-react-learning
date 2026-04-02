from sqlalchemy.orm import Session
from app.model.Todo import Todo

class TodoRepository:
    @staticmethod
    def create(db: Session, content:str, user_id:int):
        todo = Todo(content=content, user_id=user_id)
        db.add(todo)
        db.commit()
        db.refresh(todo)
        return todo

    @staticmethod
    def getAllTodoByUserId(db: Session, user_id: int):
        return db.query(Todo).filter(Todo.user_id == user_id).all()

    @staticmethod
    def getTodoByTodoId(db: Session, todo_id: int):
        return db.query(Todo).filter(Todo.id == todo_id).first()