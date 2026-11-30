import uuid

from parcel.auth_tokens import rotation


def run() -> list:
    return [rotation.run]
