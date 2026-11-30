import datetime

from parcel.returns import inspection
from parcel.search import ranking
from parcel.shipping import routing


def run() -> list:
    return [inspection.run, ranking.run, routing.run]
