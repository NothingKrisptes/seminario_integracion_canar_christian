# app/domain/entities/category.py
from dataclasses import dataclass
from datetime import datetime


@dataclass
class Category:
    """Categoría del refugio: especie o tipo de artículo (perros, gatos, accesorios...)."""

    id: int | None
    name: str
    slug: str
    description: str = ""
    is_active: bool = True
    created_at: datetime | None = None
