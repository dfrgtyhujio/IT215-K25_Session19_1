from pydantic import BaseModel, ConfigDict
from .package_schema import PackageResponse

class WarehouseBase(BaseModel):
    warehouse_name: str
    location: str

class WarehouseCreate(BaseModel):
    warehouse_name: str
    location: str

class WarehouseResponse(BaseModel):
    id: int
    warehouse_name: str
    location: str

    model_config = ConfigDict(from_attributes=True)


class WarehouseDetailResponse(BaseModel):
    id: int
    warehouse_name: str
    location: str
    packages: list[PackageResponse]

    model_config = ConfigDict(from_attributes=True)