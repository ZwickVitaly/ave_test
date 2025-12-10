import phonenumbers
from phonenumbers import NumberParseException


def validate_phone(phone: str) -> str:
    """
    Проверяет и нормализует телефонный номер, используя библиотеку Google phonenumbers.
    Формат возврата: E.164 (например, +79991234567)
    """
    if len(phone) > 50:
        raise ValueError("Телефонный номер слишком длинный")

    try:
        # Попытка парсинга. Мы предполагаем регион RU по умолчанию,
        # но библиотека автоматически обрабатывает международные форматы, начинающиеся с +.
        parsed_number = phonenumbers.parse(phone, "RU")
    except NumberParseException:
        raise ValueError("Неверный формат телефона")

    if not phonenumbers.is_valid_number(parsed_number):
        raise ValueError("Неверный телефонный номер")

    # Форматирование в E.164 (международный стандарт)
    return phonenumbers.format_number(
        parsed_number, phonenumbers.PhoneNumberFormat.E164
    )
