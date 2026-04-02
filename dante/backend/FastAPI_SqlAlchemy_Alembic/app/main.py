from fastapi import FastAPI
from app.controllers import UserController,TodoController
app = FastAPI()

app.include_router(UserController.router)
app.include_router(TodoController.router)