import typing

from parcel.admin import dashboard
from parcel.checkout import payment_step
from parcel.inventory import sync
from parcel.shipping import rate_shop


def run() -> list:
    return [dashboard.run, payment_step.run, sync.run, rate_shop.run]
