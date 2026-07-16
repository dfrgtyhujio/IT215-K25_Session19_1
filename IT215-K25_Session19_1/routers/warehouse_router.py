from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import get_db
from schemas import warehouse_schema
from services import warehouse_service

router = APIRouter(
    prefix="/warehouses",
    tags=["Warehouses"]
)


@router.post("/",response_model=warehouse_schema.WarehouseResponse,status_code=status.HTTP_201_CREATED)
def create_warehouse(payload: warehouse_schema.WarehouseCreate, db: Session = Depends(get_db)):
    create_warehouse_db = warehouse_service.handle_create_warehouse(payload, db)

    return create_warehouse_db


@router.get("/{warehouse_id}",response_model=warehouse_schema.WarehouseDetailResponse)
def get_detail_warehouse(warehouse_id: int, db: Session = Depends(get_db)):
    get_warehouse_db = warehouse_service.handle_get_detail_warehouse(warehouse_id, db)

    if not get_warehouse_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy nhà kho"
        )

    return get_warehouse_db