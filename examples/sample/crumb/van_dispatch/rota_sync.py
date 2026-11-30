import uuid

from crumb.ovens import scheduler
from crumb.pricing import engine
from crumb.util import text
from crumb.van_dispatch import handoff


def run() -> list:
    return [handoff.run, engine.run, text.run, scheduler.run]
