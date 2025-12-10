from fastapi import APIRouter, Depends, status, HTTPException, Query
from redis.asyncio import Redis
from app.src.schema.phone_address import AddressCreate, AddressUpdate, AddressResponse
from app.src.repository.phone_address_repository import PhoneAddressRepository, get_repository

router = APIRouter()


@router.get("/address", response_model=AddressResponse)
async def get_address(
    phone: str = Query(..., max_length=50, description="Телефонный номер"),
    repository: PhoneAddressRepository = Depends(get_repository),
):
    """
    Получить адрес по номеру телефона.
    """
    return await repository.get_address(phone)


@router.post(
    "/address", response_model=AddressResponse, status_code=status.HTTP_201_CREATED
)
async def create_address(
    data: AddressCreate, repository: PhoneAddressRepository = Depends(get_repository)
):
    """
    Создать новую связку телефон-адрес.
    Возвращает 409, если телефон уже существует.
    """
    return await repository.create_address(data)


@router.put("/address", response_model=AddressResponse)
async def update_address(
    data: AddressUpdate,
    phone: str = Query(
        ..., max_length=50, description="Телефонный номер для обновления"
    ),
    repository: PhoneAddressRepository = Depends(get_repository),
):
    """
    Обновить адрес для существующего номера телефона.
    Возвращает 404, если телефон не найден.
    """
    return await repository.update_address(phone, data)


@router.delete("/address", status_code=status.HTTP_204_NO_CONTENT)
async def delete_address(
    phone: str = Query(..., max_length=50, description="Телефонный номер для удаления"),
    repository: PhoneAddressRepository = Depends(get_repository),
):
    """
    Удалить связку телефон-адрес.
    """
    await repository.delete_address(phone)
