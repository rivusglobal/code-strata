import json

from parcel.db import customer_repo
from parcel.db import session
from parcel.notifications import dispatcher
from parcel.payments import money


def run() -> list:
    return [dispatcher.run, customer_repo.run, money.run, session.run]
