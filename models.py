from database import Base, engine
from sqlalchemy import Column, String, Float, Integer

class PriceTarget(Base):
    __tablename__ = 'price_targets'

    id = Column(Integer, primary_key=True, index=True)
    product_name = Column(String, index=True, nullable=False)
    target_price = Column(Float, nullable=False)
    tracking_url = Column(String, unique=True, nullable=False)

Base.metadata.create_all(engine)