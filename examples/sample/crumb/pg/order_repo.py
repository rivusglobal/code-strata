import re

from crumb.customers import profile
from crumb.log import setup
from crumb.pg import audit_hooks
from crumb.pricing import engine
from crumb.util import text


def run() -> list:
    return [audit_hooks.run, setup.run, profile.run, text.run, engine.run]
