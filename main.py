from fastapi import FastAPI
import uvicorn
from pydantic import BaseModel


app = FastAPI()



class Item(BaseModel):
    name: str
    description: str | None = None
    price: float | None = None
    tax: float | None = None


@app.get("/home")
def get_home():
    return {"message": "Hello Polina"}


if __name__ == '__main__':
    uvicorn.run("main:app", reload=True)