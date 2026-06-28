
import uuid
from app.DTOs.ItemDTO import CreateItemDTO, ItemAdminResponse
from app.Events.GameEvents import GameEvents, bus
from app.Models.Item import Item
from app.Storage.ItemRepository import ItemRepository


class CreateItemAction:
    def __init__(self, repo: ItemRepository):
        self.repo = repo

    def execute(self, dto: CreateItemDTO) -> ItemAdminResponse:
        if dto.real_price <= 0:
            raise ValueError("Le prix doit être supérieur à 0 €")

        item = Item(
            id=str(uuid.uuid4()),
            name=dto.name,
            description=dto.description,
            category=dto.category,
            real_price=dto.real_price,
            image_url=dto.image_url,
        )
        saved = self.repo.save(item)
        bus.emit(GameEvents.ITEM_CREATED, saved.name)
        return ItemAdminResponse.model_validate(saved)
