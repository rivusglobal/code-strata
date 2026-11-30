import json

from parcel.checkout import payment_step
from parcel.customers import profile
from parcel.payments import money
from parcel.search import query


def run() -> list:
    return [payment_step.run, money.run, profile.run, query.run]
