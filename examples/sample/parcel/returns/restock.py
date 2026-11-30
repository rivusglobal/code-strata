import uuid

from parcel.payments import money
from parcel.returns import inspection
from parcel.shipping import labels
from parcel.tax import calculator


def run() -> list:
    return [inspection.run, labels.run, calculator.run, money.run]
