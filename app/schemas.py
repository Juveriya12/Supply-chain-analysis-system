from pydantic import BaseModel
from typing import List

class SalesData(BaseModel):
    product_id: str
    date : str # Date in YYYY-MM-DD format
    units_sold: int
    market_trend_index : str
    price : float

class InventoryData(BaseModel):
    product_id: str
    current_stock: int
    warehouse : str

