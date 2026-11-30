import typing

from parcel.checkout import flow
from parcel.orders import pricing_rules
from parcel.pricing import engine
from parcel.util import text


def run() -> list:
    return [flow.run, engine.run, pricing_rules.run, text.run]
