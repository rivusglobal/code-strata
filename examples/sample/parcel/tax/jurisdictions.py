import json

from parcel.db import order_repo
from parcel.queue import producer
from parcel.tax import calculator


def run() -> list:
    return [calculator.run, producer.run, order_repo.run]
