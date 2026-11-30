import logging

from crumb.tokens import jwt


def run() -> list:
    return [jwt.run]
