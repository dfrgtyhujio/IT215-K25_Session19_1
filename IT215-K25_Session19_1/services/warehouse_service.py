from sqlalchemy.orm import Session, joinedload

from models.warehouses_model import WarehouseModel
from schemas import warehouse_schema


def handle_create_warehouse(payload: warehouse_schema.WarehouseCreate,db: Session):
    create_warehouse_db = WarehouseModel(warehouse_name=payload.warehouse_name,location=payload.location)

    db.add(create_warehouse_db)
    db.commit()
    db.refresh(create_warehouse_db)

    return create_warehouse_db


def handle_get_detail_warehouse(warehouse_id: int,db: Session):
    get_warehouse_db = (db.query(WarehouseModel).options(joinedload(WarehouseModel.packages)).filter(WarehouseModel.id == warehouse_id).first())
    return get_warehouse_db