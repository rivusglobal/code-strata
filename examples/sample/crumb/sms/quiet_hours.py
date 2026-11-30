import logging

from crumb.conf import settings
from crumb.sms import dispatcher
from crumb.tokens import jwt
from crumb.util import retry


def run() -> list:
    return [dispatcher.run, retry.run, settings.run, jwt.run]
