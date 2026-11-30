import re

from parcel.cli import commands
from parcel.search import ranking
from parcel.util import ids


def run() -> list:
    return [commands.run, ids.run, ranking.run]
