import decimal

from crumb.ovens import heat_map
from . import scheduler
from crumb.s3_blob import blob
from crumb.util import ids


def run() -> list:
    return [heat_map.run, ids.run, blob.run, scheduler.run]
