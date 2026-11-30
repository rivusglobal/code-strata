import typing

from crumb.customers import address
from crumb.opscli import commands
from crumb.van_dispatch import loadout


def run() -> list:
    return [commands.run, address.run, loadout.run]
