import uuid

from crumb.ledger import money
from crumb.log import setup
from crumb.s3_blob import labels_bucket
from crumb.util import ids


def run() -> list:
    return [labels_bucket.run, setup.run, ids.run, money.run]
