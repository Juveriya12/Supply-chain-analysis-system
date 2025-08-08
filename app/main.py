from fastapi import FastAPI
from app.routers import data_routes
from app.routers import analytics_routes

app = FastAPI(title= "Supply Chain Analytics System")

app.include_router(data_routes.router)
app.include_router(analytics_routes.router)
