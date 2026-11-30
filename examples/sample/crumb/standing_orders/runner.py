import uuid

from crumb.backoffice import session_ctx
from crumb.orders import events
from crumb.sms import templates
from crumb.standing_orders import skip_week
from crumb.util import ids


def run() -> list:
    return [skip_week.run, events.run, ids.run, templates.run, session_ctx.run]
