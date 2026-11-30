import uuid

from parcel.auth_tokens import jwt


def run() -> list:
    return [jwt.run]
