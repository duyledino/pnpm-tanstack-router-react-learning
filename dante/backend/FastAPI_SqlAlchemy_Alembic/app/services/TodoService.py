from app.repository.TodoRepository import TodoRepository
from sqlalchemy.orm import Session
from fastapi import HTTPException
class TodoService:
    def create(db: Session, content:str, user_id:int):
        return TodoRepository.create(db,user_id=user_id,content=content)

    def getAllTodoByUserId(db: Session, user_id: int):
        return TodoRepository.getAllTodoByUserId(db,user_id)

    def getTodoByTodoId(db: Session, todo_id: int, user_id: int):
        todo = TodoRepository.getTodoByTodoId(db,todo_id)
        if todo is None:
            raise HTTPException(status_code=404,detail="Todo Not Found")
        print("todo: ",todo.id)
        if todo.user_id != user_id:
            raise HTTPException(status_code=401,detail="Incorrect User")
        return  todo