from flask import Blueprint, jsonify
from ..services.user_service import get_all_users
from ..middleware.auth_middleware import token_required

user_bp = Blueprint("user", __name__)

@user_bp.route("/users")
@token_required
def users():
    return jsonify(get_all_users())

