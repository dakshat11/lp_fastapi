# from hashlib import sha256
from core.config import settings
from passlib.context import CryptContext

from jose import jwt

pwd_context = CryptContext(
    schemes=['argon2']
)

# def hash_password(password: str) -> str:
#     return sha256(password.encode()).hexdigest()


def hash_password(password:str) -> str:
    return pwd_context.hash(password)

def verify_password(password:str, password_hash: str) -> bool:
    return pwd_context.verify(password, password_hash)


def create_access_token(token_data: dict):

    token_data.update({"type" : "access"})

    return jwt.encode(token_data, settings.SECRET_KEY,algorithm="HS256")



def create_access_token(token_data: dict):

    token_data.update({"type" : "refresh"})

    return jwt.encode(token_data, settings.SECRET_KEY,algorithm="HS256")