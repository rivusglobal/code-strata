import datetime

from parcel.payments import money
from parcel.tax import calculator
from parcel.webhooks import carrier_events


def run() -> list:
    return [carrier_events.run, calculator.run, money.run]
