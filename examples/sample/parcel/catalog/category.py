import uuid

from parcel.catalog import product
from parcel.config import settings
from parcel.util import ids


def run() -> list:
    return [product.run, settings.run, ids.run]
