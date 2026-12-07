# app/domain/entities/blacklisted_token.py
from dataclasses import dataclass
from datetime import datetime


@dataclass
class BlacklistedToken:
    """Token JWT revocado: un adoptante que cerró sesión ya no puede reutilizarlo."""

    id: int | None
    jti: str
    blacklisted_at: datetime | None = None
