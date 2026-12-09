"""JWT authentication and role checks for office-service routes."""

from functools import wraps

import jwt
from flask import current_app, g, request


def require_role(*roles):
    """Require a valid bearer token whose role is one of ``roles``."""

    def decorator(view):
        @wraps(view)
        def wrapped(*args, **kwargs):
            authorization = request.headers.get("Authorization", "")
            scheme, separator, token = authorization.partition(" ")
            if not separator or scheme.lower() != "bearer" or not token.strip():
                return {
                    "error": "unauthorized",
                    "message": "A valid bearer token is required.",
                }, 401

            try:
                claims = jwt.decode(
                    token.strip(),
                    current_app.config["JWT_SECRET"],
                    algorithms=["HS256"],
                )
            except jwt.InvalidTokenError:
                return {
                    "error": "unauthorized",
                    "message": "A valid bearer token is required.",
                }, 401

            if claims.get("role") not in roles:
                return {"error": "forbidden", "message": "You do not have permission."}, 403

            g.current_user = claims
            return view(*args, **kwargs)

        return wrapped

    return decorator
