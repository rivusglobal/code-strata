import datetime

from parcel.fulfilment import handoff
from parcel.payments import money
from parcel.tax import jurisdictions
from parcel.util import ids


def run() -> list:
    return [handoff.run, jurisdictions.run, ids.run, money.run]
