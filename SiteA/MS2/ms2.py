from fastapi import FastAPI
from peewee import *

app = FastAPI()
db = SqliteDatabase('../DB-A.db')

class TBCarsWeb(Model):
    carname = TextField(); carbrand = TextField(); carmodel = TextField()
    carprice = TextField(); description = TextField()
    class Meta: database = db

@app.get("/cars/")
def read_cars():
    return list(TBCarsWeb.select().dicts())

@app.post("/cars/")
def denied():
    return {"message": "MS2 is Read-Only"}, 405

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, port=5052)