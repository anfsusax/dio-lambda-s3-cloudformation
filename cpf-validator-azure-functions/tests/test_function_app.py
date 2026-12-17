import json

import azure.functions as func
import pytest

from function_app import validate_cpf


def make_request(body: bytes) -> func.HttpRequest:
    return func.HttpRequest(
        method="POST",
        url="http://localhost/api/cpf/validate",
        headers={"content-type": "application/json"},
        params={},
        route_params={},
        body=body,
    )


def test_endpoint_returns_only_validation_result():
    response = validate_cpf(make_request(b'{"cpf":"012.345.678-90"}'))

    assert response.status_code == 200
    assert json.loads(response.get_body()) == {"valid": True}


def test_endpoint_returns_false_for_invalid_checksum():
    response = validate_cpf(make_request(b'{"cpf":"01234567891"}'))

    assert response.status_code == 200
    assert json.loads(response.get_body()) == {"valid": False}


@pytest.mark.parametrize("body", [b"not-json", b"[]", b'{"cpf":123}'])
def test_endpoint_rejects_malformed_json_or_cpf_field(body):
    response = validate_cpf(make_request(body))

    assert response.status_code == 400
    assert "error" in json.loads(response.get_body())


def test_endpoint_rejects_oversized_request_body():
    response = validate_cpf(make_request(b" " * 1025))

    assert response.status_code == 413
