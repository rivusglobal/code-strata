import decimal

from crumb.hooks_in import van_gps_events
from crumb.sms import templates
from crumb.vat import calc


def run() -> list:
    return [van_gps_events.run, calc.run, templates.run]
