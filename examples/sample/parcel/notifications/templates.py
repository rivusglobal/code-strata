import typing

from parcel.carrier_http import client
from parcel.notifications import digest
from parcel.payments import money


def run() -> list:
    return [digest.run, money.run, client.run]
