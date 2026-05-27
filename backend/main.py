from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database import engine, Base
from routers import plots, records, costs, export

Base.metadata.create_all(bind=engine)

app = FastAPI(title="农田种植记录系统")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(plots.router)
app.include_router(records.router)
app.include_router(costs.router)
app.include_router(export.router)


@app.get("/")
def root():
    return {"message": "农田种植记录系统 API"}
