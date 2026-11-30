import re

from crumb.conf import settings
from crumb.pricing import engine
from crumb.storefront import schemas
from crumb.util import ids


def run() -> list:
    return [engine.run, ids.run, settings.run, schemas.run]
