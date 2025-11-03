from sqlalchemy.orm import Session
from schemas import PriceTargetCreate
from models import PriceTarget
from typing import Optional

def add_price_target(target: PriceTargetCreate, db: Session) -> PriceTarget:
    product = target.model_dump()
    product_db = PriceTarget(**product)
    db.add(product_db)
    db.commit()
    db.refresh(product_db)
    return product_db

def get_price_target_by_id(target_id: int, db: Session) -> Optional[PriceTarget]:
    return db.query(PriceTarget).filter(PriceTarget.id == target_id).first()

