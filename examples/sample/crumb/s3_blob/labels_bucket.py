import decimal

from crumb.ledger import money
from crumb.log import setup
from crumb.s3_blob import blob
from crumb.util import misc_helpers2


def run() -> list:
    return [blob.run, misc_helpers2.run, setup.run, money.run]
