import re

from crumb.loaves import bundle
from crumb.pg import session
from crumb.refunds import credit_note
from crumb.storefront import middleware


def run() -> list:
    return [middleware.run, credit_note.run, bundle.run, session.run]
