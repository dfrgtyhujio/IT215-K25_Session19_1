from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import get_db
from schemas import package_schema
from services import package_service

router = APIRouter(
    prefix="/packages",
    tags=["Packages"]
)


@router.patch("/{package_id}",response_model=package_schema.PackageResponse,status_code=status.HTTP_200_OK)
def update_package(package_id: int,payload: package_schema.PackageUpdate, db: Session = Depends(get_db)):
    update_package_db = package_service.handle_update_package(package_id, payload, db)

    if not update_package_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy kiện hàng"
        )

    return update_package_db