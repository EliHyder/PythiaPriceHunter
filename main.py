from fastapi import FastAPI, Depends, HTTPException, status, BackgroundTasks
from sqlalchemy.orm import Session

from database import get_db
from repository import add_price_target, get_price_target_by_id
from schemas import PriceTargetCreate, PriceTargetResponse, CurrentPriceResponse
from scraper import simulate_scrape_price
from alerter import send_alert


app = FastAPI()

@app.post("/targets", response_model=PriceTargetResponse, status_code=status.HTTP_201_CREATED)
def create_target(target: PriceTargetCreate, db: Session = Depends(get_db)):
    return add_price_target(target, db)

@app.get("/targets/{target_id}/price", response_model=CurrentPriceResponse, status_code=status.HTTP_200_OK)
def get_target_price_by_id_router(target_id: int, db: Session = Depends(get_db)):
    target = get_price_target_by_id(target_id, db)
    if not target:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Target not Found")

    price = simulate_scrape_price(target.tracking_url)
    price_met = price <= target.target_price 
    if price_met:
        BackgroundTasks.add_task(
            send_alert, 
            target_name=target.product_name, 
            current_price=price, 
            target_price=target.target_price
        )
    return CurrentPriceResponse(product_name= target.product_name,
                                tracking_url= target.tracking_url,
                                current_price= price, target_price= target.target_price,
                                price_met= price_met)