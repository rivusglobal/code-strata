import decimal

from parcel.checkout import rollback
from parcel.payments_gateway import client
from parcel.shipping import tracking_sync
from parcel.util import ids


def run() -> list:
    return [rollback.run, ids.run, tracking_sync.run, client.run]
