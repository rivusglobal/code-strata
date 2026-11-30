from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from parcel.api import schemas

import logging
from parcel.config import settings
from parcel.logging import handlers
from parcel.orders import events
from parcel.util import ids


def run() -> list:
    return [events.run, settings.run, ids.run, handlers.run]
