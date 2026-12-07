from fastapi import FastAPI
from src.routers.hello_world_canar_christian_mp import router
from src.routers.tasks_router_canar_christian_mp import tasks_router

app = FastAPI(title="FastAPI - Christian Cañar")

app.include_router(router)
app.include_router(tasks_router)