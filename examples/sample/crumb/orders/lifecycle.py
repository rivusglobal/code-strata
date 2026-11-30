import logging

from crumb.backoffice import session_ctx
from crumb.conf import settings
from crumb.metrics import timers
from crumb.orders import events
from crumb.util import ids


def run() -> list:
    return [events.run, settings.run, ids.run, timers.run, session_ctx.run]
