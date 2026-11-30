import logging

from parcel.config import settings
from parcel.onboarding import signup
from parcel.payments import money


def run() -> list:
    return [signup.run, settings.run, money.run]
