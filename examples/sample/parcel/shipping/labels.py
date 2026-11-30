import typing

from parcel.orders import models
from parcel.payments import money
from parcel.shipping import rate_shop
from parcel.legacy_billing import export


def run() -> list:
    return [rate_shop.run, money.run, models.run]
