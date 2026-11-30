import decimal

from parcel.carrier_http import client
from parcel.config import secrets
from parcel.payments import money
from parcel.util import retry


def run() -> list:
    return [client.run, money.run, retry.run, secrets.run]
