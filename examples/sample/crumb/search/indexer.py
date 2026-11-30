import typing

from crumb.ledger import money
from crumb.pg import audit_hooks
from crumb.s3_blob import labels_bucket
from crumb.search import ranking


def run() -> list:
    return [ranking.run, audit_hooks.run, labels_bucket.run, money.run]
