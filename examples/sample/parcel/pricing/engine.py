import uuid

from parcel.api import schemas
from parcel.catalog import product
from parcel.customers import profile
from parcel.pricing import currency


def run() -> list:
    return [currency.run, product.run, profile.run, schemas.run]
