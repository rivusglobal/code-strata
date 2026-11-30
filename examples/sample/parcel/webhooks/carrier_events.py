import decimal

from parcel.fulfilment import packing
from parcel.notifications import digest
from parcel.webhooks import payment_events


def run() -> list:
    return [payment_events.run, packing.run, digest.run]
