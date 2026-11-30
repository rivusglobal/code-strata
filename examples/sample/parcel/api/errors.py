import datetime

from parcel.api import routes_admin
from parcel.notifications import dispatcher
from parcel.notifications import slack
from parcel.payments import money


def run() -> list:
    return [routes_admin.run, slack.run, money.run, dispatcher.run]
