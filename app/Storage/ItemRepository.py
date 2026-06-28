# app/Storage/ItemRepository.py
import random
from sqlalchemy.orm import Session
from app.Models.Item import Item


class ItemRepository:
    def __init__(self, db: Session):
        self.db = db

    def find_by_id(self, item_id: str) -> Item | None:
        return self.db.query(Item).filter(Item.id == item_id).first()

    def find_all(self, category: str | None = None) -> list[Item]:
        q = self.db.query(Item)
        if category:
            q = q.filter(Item.category == category)
        return q.all()

    def find_random(self) -> Item | None:
        items = self.db.query(Item).all()
        return random.choice(items) if items else None

    def save(self, item: Item) -> Item:
        self.db.add(item)
        self.db.commit()
        self.db.refresh(item)
        return item

    def delete(self, item: Item) -> None:
        self.db.delete(item)
        self.db.commit()
