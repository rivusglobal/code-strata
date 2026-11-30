import typing

from crumb.opscli import seed_data
from crumb.sms import templates
from crumb.standing_orders import runner
from crumb.util import ids


def run() -> list:
    return [seed_data.run, ids.run, runner.run, templates.run]
