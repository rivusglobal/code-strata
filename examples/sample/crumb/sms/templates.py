import uuid

from crumb.ledger import money
from crumb.pg import loaf_repo
from crumb.sms import quiet_hours


def run() -> list:
    return [quiet_hours.run, loaf_repo.run, money.run]
