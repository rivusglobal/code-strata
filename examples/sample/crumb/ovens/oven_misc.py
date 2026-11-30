import json

from crumb.ledger import money
from crumb.log import setup
from crumb.ovens import scheduler
from crumb.smtp import templates_loader


def run() -> list:
    return [scheduler.run, setup.run, templates_loader.run, money.run]
