import typing

from crumb.accounts import perms
from crumb.refunds import credit_note
from crumb.storefront import routes_orders


def run() -> list:
    return [routes_orders.run, credit_note.run, perms.run]
