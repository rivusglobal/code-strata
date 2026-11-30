import logging

from parcel.auth_tokens import jwt
from parcel.customers import preferences
from parcel.logging import setup
from parcel.util import ids


def run() -> list:
    return [preferences.run, jwt.run, ids.run, setup.run]
