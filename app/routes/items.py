from fastapi import APIRouter, HTTPException
from app.models.item import Item
from typing import List

router = APIRouter()

# in-memory store
items_db: List[Item] = [
    Item(id=1, name="Laptop", price=999.99, description="A laptop"),
    Item(id=2, name="Phone", price=499.99, in_stock=False),
]


@router.get("/", response_model=List[Item])
def get_all_items():
    return items_db


@router.get("/{item_id}", response_model=Item)
def get_item(item_id: int):
    for item in items_db:
        if item.id == item_id:
            return item
    raise HTTPException(status_code=404, detail="Item not found")


@router.post("/", response_model=Item)
def create_item(item: Item):
    # BUG 2: no duplicate ID check
    items_db.append(item)
    return item


@router.delete("/{item_id}")
def delete_item(item_id: int):
    for index, item in enumerate(items_db):
        if item.id == item_id:
            items_db.pop(index)
            return {"message": "deleted"}
    raise HTTPException(status_code=404, detail="Item not found")
