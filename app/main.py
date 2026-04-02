from fastapi import FastAPI
from app.routers import routes
from app.database import SQLModel,engine
app=FastAPI()
SQLModel.metadata.create_all(engine)
app.include_router(routes.router)
