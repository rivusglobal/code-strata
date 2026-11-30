import uuid

from crumb.loaves import bundle
from crumb.pg import session
from crumb.storefront import schemas
from crumb.van_dispatch import loadout


def run() -> list:
    return [schemas.run, loadout.run, bundle.run, session.run]
