"""Azure Functions HTTP entry point for CPF validation."""

import json

import azure.functions as func

from cpf_validator import is_valid_cpf

app = func.FunctionApp(http_auth_level=func.AuthLevel.FUNCTION)


def _json_response(payload: dict[str, object], status_code: int) -> func.HttpResponse:
    return func.HttpResponse(
        body=json.dumps(payload, ensure_ascii=False),
        status_code=status_code,
        mimetype="application/json",
    )


@app.route(route="cpf/validate", methods=["POST"])
def validate_cpf(request: func.HttpRequest) -> func.HttpResponse:
    if len(request.get_body()) > 1024:
        return _json_response(
            {"error": "Corpo da requisição excede o limite permitido."}, 413
        )

    try:
        payload = request.get_json()
    except ValueError:
        return _json_response({"error": "O corpo deve conter JSON válido."}, 400)

    if not isinstance(payload, dict) or not isinstance(payload.get("cpf"), str):
        return _json_response({"error": "Informe o campo cpf como texto."}, 400)

    return _json_response({"valid": is_valid_cpf(payload["cpf"])}, 200)
