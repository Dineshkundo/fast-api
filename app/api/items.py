from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.models import ItemDB
from app.schemas.item import ItemCreate
from app.api.deps import get_db

router = APIRouter(prefix="/items", tags=["Items"])

@router.post("/")
def create_item(item: ItemCreate, db: Session = Depends(get_db)):
    db_item = ItemDB(**item.dict())
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

@router.get("/")
def get_items(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    return db.query(ItemDB).offset(skip).limit(min(limit, 100)).all()
