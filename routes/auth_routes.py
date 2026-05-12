from flask import Blueprint, request

from routes.helpers import json_data, json_error
from services.auth_service import authenticate_user

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/v1/auth/login", methods=["POST"])
def login():
    payload = request.get_json(silent=True) or {}

    username = str(payload.get("username") or "").strip()
    password = str(payload.get("password") or "")

    if not username or not password:
        return json_error(
            "INVALID_INPUT",
            "Usuario e senha sao obrigatorios.",
            status=400
        )

    user = authenticate_user(username, password)

    if user is None:
        return json_error(
            "INVALID_CREDENTIALS",
            "Usuario ou senha invalidos.",
            status=401
        )

    return json_data({
        "user": user,
        "token": "admin-demo-token"
    })
