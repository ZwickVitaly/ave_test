from fastapi import Depends
from redis.asyncio import Redis
from fastapi import HTTPException, status
from app.src.schema.phone_address import AddressCreate, AddressUpdate, AddressResponse
from app.src.schema.validation import validate_phone
from app.settings.logger import logger
from app.src.database.connection import get_redis


class PhoneAddressRepository:
    def __init__(self, redis_client: Redis):
        self.redis = redis_client

    async def get_address(self, phone: str) -> AddressResponse:

        try:
            clean_phone = validate_phone(phone)
        except ValueError:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Неверный формат телефона",
            )

        address = await self.redis.get(clean_phone)
        if not address:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Телефонный номер не найден",
            )

        return AddressResponse(phone=clean_phone, address=address)

    async def create_address(self, data: AddressCreate) -> AddressResponse:
        exists = await self.redis.exists(data.phone)
        if exists:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Телефонный номер уже существует",
            )

        await self.redis.set(data.phone, data.address)
        logger.info(f"Created address for {data.phone}")
        return AddressResponse(phone=data.phone, address=data.address)

    async def update_address(self, phone: str, data: AddressUpdate) -> AddressResponse:
        try:
            clean_phone = validate_phone(phone)
        except ValueError:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Неверный формат телефона",
            )

        exists = await self.redis.exists(clean_phone)
        if not exists:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Телефонный номер не найден",
            )

        await self.redis.set(clean_phone, data.address)
        logger.info(f"Updated address for {clean_phone}")
        return AddressResponse(phone=clean_phone, address=data.address)

    async def delete_address(self, phone: str) -> None:
        try:
            clean_phone = validate_phone(phone)
        except ValueError:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Неверный формат телефона",
            )

        deleted_count = await self.redis.delete(clean_phone)
        if deleted_count == 0:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Телефонный номер не найден",
            )

        logger.info(f"Deleted address for {clean_phone}")


def get_repository(redis: Redis = Depends(get_redis)) -> PhoneAddressRepository:
    return PhoneAddressRepository(redis)
