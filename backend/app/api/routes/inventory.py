from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..models.product import ProductCreate, Product
from ..services.inventory_service import InventoryService

router = APIRouter(prefix="/inventory", tags=["inventory"])

@router.post("/add", response_model=Product)
async def add_product(product: ProductCreate, db: Session = Depends(get_db)):
    service = InventoryService(db)
    return service.create_product(product)
