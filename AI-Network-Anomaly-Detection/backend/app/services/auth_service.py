import configparser
import os
from datetime import datetime, timedelta
from typing import Optional
from jose import JWTError, jwt
from passlib.context import CryptContext

SECRET_KEY = "networkguard-secret-key-change-in-production"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24  # 24 hours

CONFIG_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "app.config.ini"))

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def _read_config() -> configparser.ConfigParser:
    config = configparser.ConfigParser()
    config.read(CONFIG_PATH)
    if "credentials" not in config:
        config["credentials"] = {"username": "", "hashed_password": ""}
    return config


def _write_config(config: configparser.ConfigParser):
    with open(CONFIG_PATH, "w") as f:
        config.write(f)


def hash_password(password: str) -> str:
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode["exp"] = expire
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


def get_saved_username() -> str:
    return _read_config().get("credentials", "username", fallback="")


def user_exists() -> bool:
    return bool(get_saved_username())


def create_user(username: str, password: str):
    config = _read_config()
    config["credentials"]["username"] = username
    config["credentials"]["hashed_password"] = hash_password(password)
    _write_config(config)


def authenticate_user(username: str, password: str) -> Optional[str]:
    config = _read_config()
    saved_username = config.get("credentials", "username", fallback="")
    saved_hash = config.get("credentials", "hashed_password", fallback="")
    if username != saved_username or not saved_hash:
        return None
    # If the stored value is plain text (not a bcrypt hash), compare directly
    # then re-hash and save it for future logins
    if not saved_hash.startswith("$2"):
        if password != saved_hash:
            return None
        config["credentials"]["hashed_password"] = hash_password(password)
        _write_config(config)
        return username
    if not verify_password(password, saved_hash):
        return None
    return username


def decode_token(token: str) -> Optional[str]:
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload.get("sub")
    except JWTError:
        return None
