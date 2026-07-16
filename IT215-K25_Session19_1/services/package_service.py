from sqlalchemy.orm import Session

from models.packages_model import PackageModel
from schemas import package_schema


def handle_update_package(package_id: int, payload: package_schema.PackageUpdate, db: Session):
    find_package = (db.query(PackageModel).filter(PackageModel.id == package_id).first())

    if not find_package:
        return None

    update_package_db = payload.model_dump(exclude_unset=True)

    for key, value in update_package_db.items():
        setattr(find_package, key, value)

    db.commit()
    db.refresh(find_package)

    return find_package