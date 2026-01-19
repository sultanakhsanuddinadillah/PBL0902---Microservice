from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from peewee import *

app = FastAPI()
db = SqliteDatabase('../DB-A.db')

class TBCarsWeb(Model):
    carname = TextField(); carbrand = TextField(); carmodel = TextField()
    carprice = TextField(); description = TextField()
    class Meta: database = db

db.create_tables([TBCarsWeb])

class CarSchema(BaseModel):
    carname: str; carbrand: str; carmodel: str; carprice: str; description: str

@app.get("/cars/")
def read_cars():
    return list(TBCarsWeb.select().dicts())

@app.post("/cars/")
def create_car(car: CarSchema):
    TBCarsWeb.create(**car.dict())
    return {"message": "Success"}

@app.put("/cars/{id}")
def update_car(id: int, car: CarSchema):
    TBCarsWeb.update(**car.dict()).where(TBCarsWeb.id == id).execute()
    return {"message": "Updated"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, port=5051)