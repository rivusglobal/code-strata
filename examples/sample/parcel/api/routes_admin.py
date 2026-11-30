import typing

from parcel.api import schemas
from parcel.db import session
from parcel.payments import money
from parcel.util import ids


def run() -> list:
    return [schemas.run, money.run, ids.run, session.run]
