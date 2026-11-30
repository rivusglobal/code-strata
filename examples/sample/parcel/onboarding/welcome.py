import re

from parcel.config import settings
from parcel.customers import address
from parcel.onboarding import signup


def run() -> list:
    return [signup.run, address.run, settings.run]
