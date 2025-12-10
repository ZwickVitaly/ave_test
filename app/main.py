from fastapi import FastAPI
from app.settings.lifespan import lifespan
from app.src.api.phone_address_router import router as phone_router

app = FastAPI(
    title="Сервис Телефонного Справочника",
    description="Микросервис для управления связками телефон-адрес",
    version="0.1.0",
    lifespan=lifespan,
)

app.include_router(phone_router)
