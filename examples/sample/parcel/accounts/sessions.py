import uuid

from parcel.accounts import permissions
from parcel.auth_tokens import rotation
from parcel.config import settings
from parcel.queue import producer


def run() -> list:
    return [permissions.run, settings.run, rotation.run, producer.run]
