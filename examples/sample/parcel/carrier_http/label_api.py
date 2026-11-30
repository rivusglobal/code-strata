import json

from parcel.carrier_http import client
from parcel.payments import money
from parcel.util import ids


def run() -> list:
    return [client.run, money.run, ids.run]
