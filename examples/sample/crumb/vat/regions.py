import re

from crumb.cache import ttl
from crumb.orders import pricing_rules
from crumb.pg import orm_base
from crumb.vat import exempt


def run() -> list:
    return [exempt.run, orm_base.run, pricing_rules.run, ttl.run]
