import logging

from crumb.card_gateway import client
from crumb.ledger import money
from crumb.log import setup
from crumb.refunds import intake


def run() -> list:
    return [intake.run, money.run, setup.run, client.run]
