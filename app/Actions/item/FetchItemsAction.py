# app/Actions/item/FetchItemsAction.py
from app.DTOs.ItemDTO import ItemPublicResponse
from app.Storage.ItemRepository import ItemRepository


class FetchItemsAction:
    def __init__(self, repo: ItemRepository):
        self.repo = repo

    def execute(self, category: str | None = None) -> list[ItemPublicResponse]:
        items = self.repo.find_all(category)
        return [ItemPublicResponse.model_validate(i) for i in items]
