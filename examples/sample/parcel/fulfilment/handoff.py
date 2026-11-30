import typing

from parcel.catalog import product
from parcel.fulfilment import picking
from parcel.notifications import dispatcher
from parcel.search import query


def run() -> list:
    return [picking.run, product.run, query.run, dispatcher.run]
