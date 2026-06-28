# app/DTOs/ItemDTO.py
from pydantic import BaseModel


class CreateItemDTO(BaseModel):
    name: str
    description: str
    category: str
    real_price: float
    image_url: str | None = None


class ItemPublicResponse(BaseModel):
    """Version publique : sans le vrai prix !"""
    id: str
    name: str
    description: str
    category: str
    image_url: str | None

    model_config = {"from_attributes": True}


class ItemAdminResponse(BaseModel):
    """Version admin : avec le vrai prix."""
    id: str
    name: str
    description: str
    category: str
    real_price: float
    image_url: str | None

    model_config = {"from_attributes": True}
