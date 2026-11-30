import json

from crumb.conf import settings
from crumb.loaves import bundle
from crumb.util import text


def run() -> list:
    return [bundle.run, settings.run, text.run]
