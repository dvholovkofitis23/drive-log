from fastapi import FastAPI

from .database import Base, engine
from .routers import refuels

Base.metadata.create_all(bind=engine)

app = FastAPI(title="DriveLog")
app.include_router(refuels.router)
