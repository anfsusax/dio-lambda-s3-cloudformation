import pytest

from cpf_validator import is_valid_cpf


@pytest.mark.parametrize("cpf", ["01234567890", "012.345.678-90"])
def test_accepts_valid_cpf_checksum_in_supported_formats(cpf):
    assert is_valid_cpf(cpf)


@pytest.mark.parametrize(
    "cpf",
    [
        "11111111111",
        "01234567891",
        "012.345.67890",
        " 01234567890",
        "abcdefghijk",
    ],
)
def test_rejects_repeated_digits_bad_checksum_and_malformed_values(cpf):
    assert not is_valid_cpf(cpf)
