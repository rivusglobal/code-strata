import datetime

from parcel.auth_tokens import rotation
from parcel.catalog import bundle
from parcel.util import ids
from parcel.util import text


def run() -> list:
    return [bundle.run, text.run, rotation.run, ids.run]
