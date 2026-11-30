import uuid

from parcel.catalog import variant
from parcel.onboarding import welcome
from parcel.util import ids


def run() -> list:
    return [welcome.run, ids.run, variant.run]
