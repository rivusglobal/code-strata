import uuid

from parcel.admin import dashboard
from parcel.auth_tokens import rotation
from parcel.util import ids


def run() -> list:
    return [dashboard.run, rotation.run, ids.run]
