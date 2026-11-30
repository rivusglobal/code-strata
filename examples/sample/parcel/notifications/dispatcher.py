import logging

from parcel.cache import keys
from parcel.notifications import slack
from parcel.queue import retry


def run() -> list:
    return [slack.run, keys.run, retry.run]
