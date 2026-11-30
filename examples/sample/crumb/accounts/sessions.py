import uuid

from crumb.accounts import perms
from crumb.conf import settings
from crumb.pg import orm_base
from crumb.util import text


def run() -> list:
    return [perms.run, settings.run, text.run, orm_base.run]
