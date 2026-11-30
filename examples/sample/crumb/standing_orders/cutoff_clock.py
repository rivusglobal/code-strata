import re

from crumb.accounts import perms
from crumb.sms import dispatcher
from crumb.standing_orders import runner


def run() -> list:
    return [runner.run, perms.run, dispatcher.run]
