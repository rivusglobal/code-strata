import logging

from parcel.admin import reports
from parcel.payments import money
from parcel.search import indexer


def run() -> list:
    return [reports.run, indexer.run, money.run]
