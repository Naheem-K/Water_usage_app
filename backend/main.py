from fastapi import FastAPI, Request, Form, Depends
from fastapi.responses import HTMLResponse, FileResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from datetime import date as dt_date
from pydantic import BaseModel

from backend.database import Base, engine, get_db, pwd_context
from backend.models import User, WaterUsage

app = FastAPI()

# Create tables
Base.metadata.create_all(bind=engine)

# Mount static files & templates
app.mount("/static", StaticFiles(directory="backend/static"), name="static")
templates = Jinja2Templates(directory="backend/templates")

# Pydantic schema for signup
class UserSchema(BaseModel):
    email: str
    password: str

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/add-usage", response_class=HTMLResponse)
def add_usage_form(request: Request):
    return templates.TemplateResponse("usage_form.html", {"request": request})

@app.get("/favicon.ico")
async def favicon():
    return FileResponse("backend/static/favicon.ico")

@app.get("/report", response_class=HTMLResponse)
def report_page(request: Request):
    labels = ["Tap", "Shower", "Kitchen", "Washing"]
    values = [50, 120, 40, 80]  # Replace with real DB data
    return templates.TemplateResponse("usage_report.html", {
        "request": request,
        "labels": labels,
        "values": values
    })

@app.post("/signup")
def signup(user: UserSchema, db: Session = Depends(get_db)):
    try:
        hashed_password = pwd_context.hash(user.password[:72])
        db_user = User(email=user.email, password=hashed_password)
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        return {"message": "User created successfully", "user": db_user.email}
    except Exception as e:
        import traceback
        print(traceback.format_exc())
        return {"error": str(e)}

@app.post("/usage/add")
async def add_usage(
    tap_liters: float = Form(...),
    shower_liters: float = Form(...),
    kitchen_liters: float = Form(...),
    washing_machine_liters: float = Form(...),
    db: Session = Depends(get_db)
):
    usage = WaterUsage(
        date=dt_date.today(),
        tap_liters=tap_liters,
        shower_liters=shower_liters,
        kitchen_liters=kitchen_liters,
        washing_machine_liters=washing_machine_liters
    )

    db.add(usage)
    db.commit()
    db.refresh(usage)

    return RedirectResponse("/", status_code=303)
