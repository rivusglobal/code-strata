import decimal

from parcel.payments import money
from parcel.returns import intake
from parcel.webhooks import payment_events


def run() -> list:
    return [payment_events.run, money.run, intake.run]
