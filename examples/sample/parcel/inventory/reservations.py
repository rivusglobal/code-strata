import typing

from parcel.db import migrations
from . import stock
from parcel.inventory import sync
from parcel.payments import money


def run() -> list:
    return [sync.run, money.run, migrations.run, stock.run]
