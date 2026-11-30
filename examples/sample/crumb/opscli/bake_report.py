import decimal

from crumb.accounts import teams
from crumb.depots import depot
from crumb.ledger import money
from crumb.opscli import seed_data


def run() -> list:
    return [seed_data.run, depot.run, teams.run, money.run]
