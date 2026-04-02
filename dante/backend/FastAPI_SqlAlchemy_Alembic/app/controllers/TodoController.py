from fastapi import Depends, HTTPException,APIRouter
from sqlalchemy.orm import Session
from fastapi.security import HTTPBearer

from app.config.deps import get_current_user
from app.db.deps import get_db
from app.services.TodoService import TodoService
from app.services.UserService import UserService

security = HTTPBearer()
router = APIRouter(prefix="/todos",tags=["todo"],dependencies=[Depends(security)])

@router.post("/")
def createATodo(content:str,db: Session = Depends(get_db),current_user = Depends(get_current_user)):
    return TodoService.create(db,content=content,user_id=current_user.id)

@router.get("/")
def register(db: Session = Depends(get_db),current_user = Depends(get_current_user)):
    return TodoService.getAllTodoByUserId(db,user_id=current_user.id)

@router.get("/{todo_id}")
def getATodoByTodoId(todo_id: int,db: Session = Depends(get_db),current_user = Depends(get_current_user)):
    return TodoService.getTodoByTodoId(db,todo_id=todo_id,user_id=current_user.id)