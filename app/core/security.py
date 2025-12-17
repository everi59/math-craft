import hashlib
import hmac
from datetime import datetime, timedelta

import jwt

from app.core.config import settings


def get_password_hash(password: str) -> str:
    """Hash password using sha256."""
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Constant time compare for password verification."""
    return hmac.compare_digest(get_password_hash(plain_password), hashed_password)


def create_access_token(subject: str, expires_minutes: int | None = None) -> str:
    expire = datetime.utcnow() + timedelta(minutes=expires_minutes or settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode = {"sub": subject, "exp": expire}
    return jwt.encode(to_encode, settings.SECRET_KEY, algorithm="HS256")


def decode_access_token(token: str) -> str:
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=["HS256"])
        sub = payload.get("sub")
        if sub is None:
            raise jwt.InvalidTokenError("Missing subject")
        return sub
    except jwt.ExpiredSignatureError as exc:
        raise jwt.InvalidTokenError("Token expired") from exc
    except jwt.InvalidTokenError:
        raise

