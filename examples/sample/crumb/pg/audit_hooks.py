import decimal

from crumb.backoffice import session_ctx
from crumb.ledger import money
from crumb.pg import orm_base
from crumb.util import text


def run() -> list:
    return [orm_base.run, money.run, text.run, session_ctx.run]
