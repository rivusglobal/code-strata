import typing

from parcel.cli import commands
from parcel.config import settings
from parcel.inventory import stock
from parcel.pricing import surcharge


def run() -> list:
    return [commands.run, surcharge.run, settings.run, stock.run]
