import logging

from crumb.depots import depot
from crumb.util import ids
from crumb.util import misc_helpers2


def run() -> list:
    return [depot.run, ids.run, misc_helpers2.run]
