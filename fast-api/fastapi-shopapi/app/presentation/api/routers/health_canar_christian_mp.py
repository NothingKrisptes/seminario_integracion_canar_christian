# app/presentation/api/routers/health.py
from fastapi import APIRouter

router = APIRouter(tags=["health"])


@router.get("/health/")
def health_check() -> dict[str, str]:
    """Endpoint de salud del Refugio de Mascotas — mismo contrato que la API original."""
    return {"status": "ok", "version": "1.0"}
