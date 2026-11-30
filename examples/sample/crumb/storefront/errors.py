import typing

from crumb.routing import tracking_sync
from crumb.storefront import schemas


def run() -> list:
    return [schemas.run, tracking_sync.run]
