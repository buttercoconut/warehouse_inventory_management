from fastapi import FastAPI
from .api.routes import inventory, user
from .database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Warehouse Inventory API")

app.include_router(inventory.router)
app.include_router(user.router)
