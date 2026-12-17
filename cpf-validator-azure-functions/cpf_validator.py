"""Validação local do formato e dos dígitos verificadores de CPF."""

import re

_DIGITS_PATTERN = re.compile(r"[0-9]{11}\Z")
_MASKED_PATTERN = re.compile(r"[0-9]{3}\.[0-9]{3}\.[0-9]{3}-[0-9]{2}\Z")


def _normalize_cpf(value: str) -> str | None:
    if _DIGITS_PATTERN.fullmatch(value):
        return value
    if _MASKED_PATTERN.fullmatch(value):
        return value.replace(".", "").replace("-", "")
    return None


def is_valid_cpf(value: str) -> bool:
    """Return whether a CPF has valid syntax and check digits."""
    if not isinstance(value, str):
        return False

    digits = _normalize_cpf(value)
    if digits is None or digits == digits[0] * 11:
        return False

    numbers = [int(digit) for digit in digits]
    first_sum = sum(
        number * weight for number, weight in zip(numbers[:9], range(10, 1, -1))
    )
    first_digit = 0 if first_sum % 11 < 2 else 11 - first_sum % 11
    if numbers[9] != first_digit:
        return False

    second_sum = sum(
        number * weight for number, weight in zip(numbers[:10], range(11, 1, -1))
    )
    second_digit = 0 if second_sum % 11 < 2 else 11 - second_sum % 11
    return numbers[10] == second_digit
