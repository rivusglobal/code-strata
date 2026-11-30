import uuid

from crumb.orders import models
from crumb.util import retry


def run() -> list:
    return [retry.run, models.run]
