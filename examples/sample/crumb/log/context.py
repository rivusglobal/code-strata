import re

from crumb.backoffice import session_ctx
from crumb.log import setup


def run() -> list:
    return [setup.run, session_ctx.run]
