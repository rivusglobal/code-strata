import json

from parcel.cli import main
from parcel.config import settings
from parcel.onboarding import kyc
from parcel.payments import money


def run() -> list:
    return [main.run, money.run, kyc.run, settings.run]
