from pydantic import BaseModel, Field, field_validator
from app.src.schema.validation import validate_phone


class AddressBase(BaseModel):
    address: str = Field(..., max_length=500, description="Адрес клиента")


class AddressCreate(AddressBase):
    phone: str = Field(..., max_length=50, description="Телефонный номер")

    @field_validator("phone")
    @classmethod
    def check_phone(cls, v: str) -> str:
        try:
            return validate_phone(v)
        except ValueError as e:
            raise ValueError(str(e))


class AddressUpdate(AddressBase):
    pass


class AddressResponse(AddressBase):
    phone: str = Field(..., description="Телефонный номер")
