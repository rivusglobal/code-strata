import datetime

from crumb.hooks_in import sig_check
from crumb.log import setup
from crumb.van_dispatch import handoff
from crumb.van_dispatch import loadout


def run() -> list:
    return [sig_check.run, setup.run, handoff.run, loadout.run]
