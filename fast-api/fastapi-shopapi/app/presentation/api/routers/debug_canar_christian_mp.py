# app/presentation/api/routers/debug.py
from datetime import datetime, timezone

from fastapi import APIRouter

from app.presentation.api.schemas.user import UserOut

router = APIRouter(tags=["debug"])


@router.get("/_debug/users-sample/", response_model=UserOut)
def users_sample() -> UserOut:
    """Adoptante de ejemplo para probar el contrato de UserOut del refugio."""
    return UserOut(
        id=999,
        username="adoptante_demo",
        email="demo@refugio.test",
        first_name="Christian",
        last_name="Cañar",
        is_staff=False,
        is_active=True,
        date_joined=datetime.now(timezone.utc),
    )
