import logging

from parcel.checkout import payment_step
from parcel.payments import refunds
from parcel.util import ids
from parcel.util import text


def run() -> list:
    return [payment_step.run, text.run, refunds.run, ids.run]
