import logging

from parcel.api import errors
from parcel.config import settings
from parcel.db import session
from parcel.pricing import currency
from parcel.returns import refund


def run() -> list:
    return [errors.run, currency.run, refund.run, settings.run, session.run]
