from pydantic import BaseModel, ConfigDict

class PriceTargetBase(BaseModel):
    product_name: str
    target_price: float
    tracking_url: str

class PriceTargetCreate(PriceTargetBase):
    pass

class PriceTargetResponse(PriceTargetBase):
    id: int

    model_config = ConfigDict(from_attributes=True)


class CurrentPriceResponse(BaseModel):
    product_name: str

    tracking_url: str

    current_price: float

    target_price: float

    price_met: bool