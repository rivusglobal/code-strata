import datetime

from crumb.accounts import perms
from crumb.customers import profile
from crumb.storefront import paging


def run() -> list:
    return [paging.run, profile.run, perms.run]
