import uuid

from parcel.db import migrations
from parcel.payments import money


def run() -> list:
    return [migrations.run, money.run]
