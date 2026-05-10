from .services.inventory_service import InventoryService
from .models.product import ProductCreate

class InventoryService:
    def __init__(self, db):
        self.db = db

    def create_product(self, product_in: ProductCreate):
        # Simplified: just return a dummy product
        return ProductCreate(name=product_in.name, sku=product_in.sku, description=product_in.description)
