import datetime

from crumb.orders import models
from crumb.pricing import engine
from crumb.standing_orders import skip_week


def run() -> list:
    return [skip_week.run, engine.run, models.run]
