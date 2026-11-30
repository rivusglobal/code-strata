import datetime

from parcel.api import middleware
from parcel.logging import context
from parcel.search import query


def run() -> list:
    return [middleware.run, query.run, context.run]
