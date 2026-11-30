import json

from parcel.carrier_http import label_api
from parcel.config import settings
from parcel.logging import setup
from parcel.notifications import templates


def run() -> list:
    return [templates.run, setup.run, label_api.run, settings.run]
