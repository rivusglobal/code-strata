import uuid

from parcel.api import routes_admin
from parcel.fulfilment import handoff
from parcel.payments import money


def run() -> list:
    return [routes_admin.run, handoff.run, money.run]
