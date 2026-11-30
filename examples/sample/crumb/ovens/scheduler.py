import decimal

from crumb.card_gateway import webhooks
from crumb.maps_http import route_api
from crumb.ovens import heat_map
from crumb.util import ids


def run() -> list:
    return [heat_map.run, webhooks.run, route_api.run, ids.run]
