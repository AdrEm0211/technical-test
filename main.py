import os
from typing import Literal
from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from src.utils.db import init_db
from src.repositories.record_repository import RecordRepository
from src.services.api_service import APIService
from src.services.loader_service import LoaderService
from src.services.improvement_service import ImprovementService

# Config & App

USER_ID = os.getenv("USER_ID", "G987AG")
API_BASE_URL = os.getenv("API_BASE_URL", "https://4advance.co/testapi/get.php")

app = FastAPI(title="Prueba Técnica - CRUD + SOLID + API")

# Wiring (DI)
init_db()
repo = RecordRepository()
api = APIService(API_BASE_URL, USER_ID)
loader = LoaderService(api, repo)
improver = ImprovementService(api, repo)

# Models (request bodies)
class RecordIn(BaseModel):
    value: int
    category: Literal["bad", "medium", "good"]  # validación estricta

# Root UI
@app.get("/")
def root():
    return RedirectResponse(url="/ui")

# CRUD Endpoints
@app.get("/records")
def list_records():
    return [{"id": r[0], "value": r[1], "category": r[2], "created_at": r[3]} for r in repo.list()]

@app.post("/records")
def create_record(rec: RecordIn):
    rid = repo.create(rec.value, rec.category)
    return {"id": rid}

@app.put("/records/{rid}")
def update_record(rid: int, rec: RecordIn):
    repo.update(rid, rec.value, rec.category)
    return {"ok": True}

@app.delete("/records/{rid}")
def delete_record(rid: int):
    repo.delete(rid)
    return {"ok": True}

@app.delete("/records")
def delete_all_records():
    repo.delete_all()
    return {"ok": True}

# Actions (prueba técnica)
@app.post("/load-initial")
def load_initial():
    # 100 requeridas
    return {"saved": loader.run_initial(100)}

_last_improve_stats = None  # cache en memoria (simple)

@app.post("/improve")
def improve():
    global _last_improve_stats
    _last_improve_stats = improver.sweep_until_no_bad()
    return _last_improve_stats

# Reports
@app.get("/report")
def report():
    rows = repo.list()
    total = len(rows)
    by_cat = {}
    for _, v, c, _ in rows:
        by_cat[c] = by_cat.get(c, 0) + 1
    return {"total_records": total, "by_category": by_cat}

@app.get("/report/extended")
def report_extended():
    base = report()
    return {
        **base,
        "initial_calls": 100,
        **(_last_improve_stats or {}),
    }

# Static UI
app.mount("/ui", StaticFiles(directory="ui", html=True), name="ui")
