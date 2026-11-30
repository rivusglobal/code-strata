import typing

from crumb.depots import depot
from crumb.maps_http import client
from crumb.util import misc_helpers2


def run() -> list:
    return [client.run, depot.run, misc_helpers2.run]
