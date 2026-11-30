import decimal

from parcel.config import settings
from parcel.inventory import reservations
from parcel.mailer import templates_loader


def run() -> list:
    return [reservations.run, templates_loader.run, settings.run]
