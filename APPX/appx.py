from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
import requests
import os

app = FastAPI()

# Setup Template
template_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'templates')
templates = Jinja2Templates(directory=template_dir)

def get_data(url):
    try:
        response = requests.get(url, timeout=2)
        return response.json() if response.status_code == 200 else []
    except:
        return []

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    rows_dba = get_data("http://localhost:5051/cars/")
    rows_dbb = get_data("http://localhost:5053/cars/")
    return templates.TemplateResponse("index.html", {
        "request": request, "rows_dba": rows_dba, "rows_dbb": rows_dbb
    })

@app.get("/ms{ms_id}", response_class=HTMLResponse)
async def view_ms(request: Request, ms_id: int):
    port = 5050 + ms_id
    server_name = f"MS{ms_id}"
    db_name = "DB-B" if ms_id == 3 else "DB-A"
    rows = get_data(f"http://localhost:{port}/cars/")
    return templates.TemplateResponse("indexms.html", {
        "request": request, "rows": rows, "servermana": server_name, "DB": db_name
    })

@app.get("/createcar/{ms}", response_class=HTMLResponse)
async def create_page(request: Request, ms: str):
    return templates.TemplateResponse("createcar.html", {"request": request, "servermana": ms})

@app.post("/createcarsave_{ms}")
async def save_car(
    ms: str, 
    carName: str = Form(...), carBrand: str = Form(...), 
    carModel: str = Form(...), carPrice: str = Form(...)
):
    # Jika input dari MS2, arahkan ke MS1 (Port 5051)
    target_port = 5053 if ms.lower() == "ms3" else 5051
    payload = {
        "carname": carName, "carbrand": carBrand, 
        "carmodel": carModel, "carprice": carPrice, 
        "description": f"Input via {ms.upper()}"
    }
    requests.post(f"http://localhost:{target_port}/cars/", json=payload)
    return RedirectResponse(url="/", status_code=303)

@app.get("/updatecar", response_class=HTMLResponse)
async def update_page(request: Request):
    rows_ms1 = get_data("http://localhost:5051/cars/")
    rows_ms3 = get_data("http://localhost:5053/cars/")
    return templates.TemplateResponse("updatecar.html", {
        "request": request, "rows_ms1": rows_ms1, "rows_ms3": rows_ms3
    })

@app.post("/updatecarsave")
async def update_save(
    carId: int = Form(...), msTarget: str = Form(...),
    carName: str = Form(...), carBrand: str = Form(...),
    carModel: str = Form(...), carPrice: str = Form(...)
):
    target_port = 5053 if msTarget == "MS3" else 5051
    payload = {
        "carname": carName, "carbrand": carBrand,
        "carmodel": carModel, "carprice": carPrice,
        "description": f"Updated via {msTarget}"
    }
    requests.put(f"http://localhost:{target_port}/cars/{carId}", json=payload)
    return RedirectResponse(url="/", status_code=303)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)