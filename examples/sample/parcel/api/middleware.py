import uuid

from parcel.api import pagination
from parcel.checkout import rollback
from parcel.notifications import digest


def run() -> list:
    return [pagination.run, digest.run, rollback.run]
