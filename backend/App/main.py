from fastapi import FastAPI
from App.api.routes_pa import router as pa_router

app=FastAPI(title= "Autonomous Medical Beuraeuracy Busting Agent API")

app.include_router(pa_router,prefix="/pa",tags=["PA Requests"])

@app.get("/")
def root():
    return {"Autonomous Medical Beuraeuracy Busting Agent API is running"}