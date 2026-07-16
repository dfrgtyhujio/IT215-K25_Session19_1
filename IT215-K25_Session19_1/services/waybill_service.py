from sqlalchemy.orm import Session

from models.waybills_model import WaybillModel


def handle_delete_waybill(waybill_id: int,db: Session):
    delete_waybill_db = (db.query(WaybillModel).filter(WaybillModel.id == waybill_id).first())

    if not delete_waybill_db:
        return False

    db.delete(delete_waybill_db)
    db.commit()

    return True