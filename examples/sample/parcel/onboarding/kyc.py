import logging

from parcel.logging import setup
from parcel.onboarding import signup
from parcel.shipping import rate_shop


def run() -> list:
    return [signup.run, setup.run, rate_shop.run]
