import datetime

from parcel.api import routes_admin
from parcel.payments import money


def run() -> list:
    return [routes_admin.run, money.run]
