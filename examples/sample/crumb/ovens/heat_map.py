import json

from crumb.backoffice import session_ctx
from crumb.ledger import money
from crumb.ovens import capacity
from crumb.pg import session
from crumb.util import ids


def run() -> list:
    return [capacity.run, money.run, ids.run, session.run, session_ctx.run]
