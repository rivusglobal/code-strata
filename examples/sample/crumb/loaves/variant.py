import uuid

from crumb.loaves import product
from crumb.util import ids
from crumb.util import misc_helpers2


def run() -> list:
    return [product.run, ids.run, misc_helpers2.run]
