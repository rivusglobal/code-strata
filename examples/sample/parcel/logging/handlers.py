import typing

from parcel.logging import setup
from parcel.notifications import slack


def run() -> list:
    return [setup.run, slack.run]
