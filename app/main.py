from app.schemas import OptimizationRequest, OptimizationResponse
from app.services.portfolio import run_optimization
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from app import models, repository
from app.db import Base, engine, get_db
from app.schemas import RunOut
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi import Request
from pathlib import Path


Base.metadata.create_all(bind=engine)

app = FastAPI(title="StoneHedge")

BASE_DIR = Path(__file__).resolve().parent

app.mount(
    "/static",
    StaticFiles(directory=BASE_DIR / "static"),
    name="static"
)

templates = Jinja2Templates(directory=BASE_DIR / "templates")

@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )


@app.post("/optimize", response_model=OptimizationResponse)
def optimize(request: OptimizationRequest, db: Session = Depends(get_db)):
    result = run_optimization(request.max_crypto, request.amount_rub)
    repository.save_run(db, result)

    return result


@app.get("/history", response_model=list[RunOut])
def history(limit: int = 20, db: Session = Depends(get_db)):
    return repository.get_recent_runs(db, limit)