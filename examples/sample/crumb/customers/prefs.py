import decimal

from crumb.conf import settings
from crumb.customers import profile
from crumb.log import setup


def run() -> list:
    return [profile.run, settings.run, setup.run]
