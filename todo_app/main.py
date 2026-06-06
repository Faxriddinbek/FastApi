import uvicorn # bu Djangodagi runserver kabi ishledi
from fastapi import FastAPI
from todo_app.routes import index_router, todo_router
from todo_app.database.config import Base, engine

app = FastAPI()

app.include_router(todo_router)

app.include_router(index_router)

Base.metadata.create_all(bind=engine)# database fileyini yaratish

if __name__ == "__main__":
    uvicorn.run("main:app", port=8000, reload=True)
