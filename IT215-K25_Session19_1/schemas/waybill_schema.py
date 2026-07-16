from pydantic import BaseModel


class WaybillWaybillBase(BaseModel):
    tracking_number: str
    shipping_status: str
    package_id: int