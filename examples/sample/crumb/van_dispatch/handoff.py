import typing

from crumb.depots import depot
from crumb.ovens import capacity
from crumb.van_dispatch import loadout


def run() -> list:
    return [loadout.run, capacity.run, depot.run]
