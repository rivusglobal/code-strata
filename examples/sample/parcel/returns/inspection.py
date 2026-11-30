import re

from parcel.logging import setup
from parcel.returns import restock
from parcel.tax import jurisdictions


def run() -> list:
    return [restock.run, setup.run, jurisdictions.run]
