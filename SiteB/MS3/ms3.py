from fastapi import FastAPI
from pydantic import BaseModel
from peewee import *

app = FastAPI()
db = SqliteDatabase('DB-B.db')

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
    return {"message": "Success in DB-B"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, port=5053)