import json

from crumb.ledger import money
from crumb.log import setup
from crumb.orders import models
from crumb.pricing import surcharge


def run() -> list:
    return [surcharge.run, models.run, setup.run, money.run]
