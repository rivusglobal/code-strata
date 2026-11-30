import typing

from crumb.card_gateway import client
from crumb.conf import settings
from crumb.loaves import bundle
from crumb.util import ids


def run() -> list:
    return [client.run, ids.run, settings.run, bundle.run]
