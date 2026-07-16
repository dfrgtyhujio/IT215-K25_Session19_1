from fastapi import FastAPI

from database import Base, engine

from routers.warehouse_router import router as warehouse_router
from routers.package_router import router as package_router
from routers.waybill_router import router as waybill_router

import models

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(warehouse_router)
app.include_router(package_router)
app.include_router(waybill_router)