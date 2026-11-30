import datetime

from crumb.backoffice import audit_view
from crumb.dough_planning import plan
from crumb.ledger import money
from crumb.standing_orders import skip_week


def run() -> list:
    return [audit_view.run, plan.run, skip_week.run, money.run]
