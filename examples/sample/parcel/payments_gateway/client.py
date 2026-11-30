import typing

from parcel.auth_tokens import jwt
from parcel.payments import money


def run() -> list:
    return [jwt.run, money.run]
