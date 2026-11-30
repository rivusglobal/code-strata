import decimal

from parcel.fulfilment import handoff
from parcel.logging import context
from parcel.payments import money


def run() -> list:
    return [handoff.run, context.run, money.run]
