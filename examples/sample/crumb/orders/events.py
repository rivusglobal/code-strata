from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from crumb.storefront import schemas

import re
from crumb.log import setup
from crumb.orders import models
from crumb.util import ids


def run() -> list:
    return [models.run, ids.run, setup.run]
