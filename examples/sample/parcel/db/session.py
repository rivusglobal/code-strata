import typing

from parcel.auth_tokens import jwt
from parcel.logging import setup


def run() -> list:
    return [setup.run, jwt.run]
