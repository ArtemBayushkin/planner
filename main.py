from typing import Optional, Annotated
from fastapi import FastAPI, Depends
import uvicorn
from pydantic import BaseModel

from contextlib import asynccontextmanager

from database import delete_tables, create_tables


@asynccontextmanager
async def lifespan(app: FastAPI):
    await delete_tables()
    print("Lifespan: База очищена")
    await create_tables()
    print("Lifespan: База готова к работе")
    yield
    print("Выключение")



app = FastAPI(lifespan=lifespan)



class STaskAdd(BaseModel):
    name: str
    description: Optional[str] = None

tasks = []


@app.post("/tasks")
async def add_task(
        task: Annotated[STaskAdd, Depends()],
):
    tasks.append(task)
    print(task)
    return {"ok": True}

#@app.get("/tasks")
#def get_tasks():
#    tasks = STask(name="Hello Polina")
#    return {"data": tasks}


@app.get("/home")
def get_home():
    return {"message": "Hello Polina"}


if __name__ == '__main__':
    uvicorn.run("main:app", reload=True)