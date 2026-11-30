import re

from parcel.config import settings
from parcel.mailer import smtp
from parcel.payments import money
from parcel.util import ids


def run() -> list:
    return [smtp.run, settings.run, ids.run, money.run]
