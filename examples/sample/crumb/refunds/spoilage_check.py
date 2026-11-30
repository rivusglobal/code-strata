import decimal

from crumb.accounts import teams
from crumb.log import setup
from crumb.refunds import intake
from crumb.vat import regions


def run() -> list:
    return [intake.run, setup.run, regions.run, teams.run]
