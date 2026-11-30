"""Generates the sample repo (a fake parcel-shipping web-service monorepo) deterministically.

    python examples/generate_sample.py        # rewrites examples/sample/parcel and layers.json

Edit COMPONENTS / BREAKS, regenerate, then update the golden numbers in tests/test_golden.py.
"""

from __future__ import annotations

import hashlib
import json
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent / "sample"
BANDS = [
    ("edge", "#8CFF7A"),
    ("workflows", "#52F0A4"),
    ("services", "#3EDDD2"),
    ("domain", "#3DBEFF"),
    ("adapters", "#4C98FF"),
    ("platform", "#6E86FF"),
]
ALLOW = {
    "edge": ["workflows", "services", "domain", "platform"],
    "workflows": ["services", "domain", "platform"],
    "services": ["domain", "adapters", "platform"],
    "domain": ["platform"],
    "adapters": ["domain", "platform"],
    "platform": [],
}
COMPONENTS = {
    "edge": {
        "api": "routes_orders routes_parcels routes_customers routes_admin routes_tracking schemas deps middleware errors pagination",
        "cli": "main commands migrate seed",
        "webhooks": "carrier_events payment_events signature replay",
        "admin": "dashboard reports audit",
    },
    "workflows": {
        "checkout": "flow cart_lock payment_step confirm rollback",
        "fulfilment": "picking packing handoff batching",
        "returns": "intake inspection refund restock",
        "onboarding": "signup verify kyc welcome",
    },
    "services": {
        "pricing": "engine surcharge promotions currency rounding",
        "inventory": "stock reservations sync forecast",
        "shipping": "rate_shop labels routing tracking_sync",
        "notifications": "dispatcher templates slack digest",
        "accounts": "sessions permissions teams",
        "search": "indexer query ranking",
        "tax": "calculator jurisdictions exemptions",
    },
    "domain": {
        "orders": "models lifecycle pricing_rules invariants events",
        "catalog": "product variant bundle category",
        "customers": "profile address preferences",
        "carriers": "carrier service_level zones",
        "payments": "ledger money refunds",
    },
    "adapters": {
        "db": "session orm_base order_repo parcel_repo customer_repo migrations",
        "queue": "producer consumer retry dead_letter",
        "payments_gateway": "client webhooks idempotency",
        "carrier_http": "client rate_api label_api",
        "cache": "redis_cache keys ttl",
        "mailer": "smtp templates_loader",
        "storage": "blob labels_bucket",
    },
    "platform": {
        "config": "loader settings secrets",
        "logging": "setup handlers context",
        "metrics": "registry timers",
        "util": "dates ids retry text",
        "auth_tokens": "jwt rotation",
    },
}
# the planted rule breaks: importer -> imported (all by module name)
BREAKS = [
    ("orders.pricing_rules", "db.session"),  # domain reaches the database
    ("orders.models", "db.orm_base"),  # domain model extends the ORM base
    ("api.routes_orders", "db.session"),  # a route handler talks to the DB directly
    ("api.routes_admin", "db.session"),
    ("checkout.payment_step", "payments_gateway.client"),  # workflow bypasses the payments service
    ("pricing.engine", "api.schemas"),  # a service imports a web schema
    ("inventory.sync", "checkout.flow"),  # service calls up into a workflow
    ("customers.profile", "accounts.sessions"),  # domain imports a service
    ("db.order_repo", "pricing.engine"),  # a repository calls business logic
    ("cache.redis_cache", "api.deps"),  # infrastructure imports a request dependency
    ("util.dates", "orders.models"),  # the shared toolbox imports a domain model
    ("logging.handlers", "notifications.slack"),  # logging pages Slack
]
UNRESOLVED = [("shipping.labels", "legacy_billing.export"), ("tax.exemptions", "legacy_billing.rules")]
TYPE_ONLY = {"orders.lifecycle": "api.schemas"}  # imported under TYPE_CHECKING: must not count as an edge
RELATIVE = {"inventory.reservations": "inventory.stock"}  # written as `from . import stock`
STDLIB = ["json", "logging", "datetime", "uuid", "re", "typing", "decimal"]


def pick(key: str, n: int) -> int:
    return int(hashlib.sha256(key.encode()).hexdigest(), 16) % n


def main(dest: Path = HERE) -> None:
    mods: dict[str, tuple[str, str]] = {}  # "comp.name" -> (band, comp)
    order = []
    for band, comps in COMPONENTS.items():
        for comp, names in comps.items():
            for name in names.split():
                mods[f"{comp}.{name}"] = (band, comp)
                order.append(f"{comp}.{name}")
    lower = {b: [b2 for b2 in ALLOW[b]] for b in ALLOW}
    imports: dict[str, list[str]] = {m: [] for m in mods}
    for m in order:
        band, comp = mods[m]
        peers = [x for x in order if mods[x][1] == comp and x != m]
        if peers and m.split(".")[1] not in ("models", "client", "session"):
            imports[m].append(peers[pick(m + "peer", len(peers))])
        pool = {b: [x for x in order if mods[x][0] == b] for b in lower[band]}
        for k in range(2 + pick(m + "n", 2)):
            b = lower[band][pick(f"{m}b{k}", len(lower[band]))] if lower[band] else None
            if b is None:
                continue
            # hubs: platform config/logging are imported far more than the rest
            cands = pool[b]
            hub = [x for x in cands if x in ("config.settings", "logging.setup", "util.ids", "money") or x.endswith("payments.money")]
            t = hub[pick(f"{m}h{k}", len(hub))] if hub and pick(f"{m}hub{k}", 3) else cands[pick(f"{m}t{k}", len(cands))]
            if t != m and t not in imports[m]:
                imports[m].append(t)
    for a, b in BREAKS:
        assert a in mods and b in mods, (a, b)
        imports[a].append(b)

    for m, t in RELATIVE.items():
        if t not in imports[m]:
            imports[m].append(t)
    out = dest / "parcel"
    if out.exists():
        shutil.rmtree(out)
    for comp in sorted({c for _, c in mods.values()}):
        (out / comp).mkdir(parents=True)
        (out / comp / "__init__.py").write_text("")
    for m, targets in imports.items():
        comp, name = m.split(".")
        lines = [f"import {STDLIB[pick(m + 'std', len(STDLIB))]}", ""]
        for t in sorted(targets):
            tc, tn = t.split(".")
            lines.append(f"from . import {tn}" if RELATIVE.get(m) == t else f"from parcel.{tc} import {tn}")
        for a, b in UNRESOLVED:
            if a == m:
                lines.append(f"from parcel.{b.split('.')[0]} import {b.split('.')[1]}")
        if m in TYPE_ONLY:
            tc, tn = TYPE_ONLY[m].split(".")
            lines[:2] = ["from typing import TYPE_CHECKING", "", f"if TYPE_CHECKING:", f"    from parcel.{tc} import {tn}", "", lines[0]]
        used = [t.split(".")[1] for t in targets]
        lines += ["", "", f"def run() -> list:", f"    return [{', '.join(f'{u}.run' for u in used)}]" if used else "    return []"]
        (out / comp / f"{name}.py").write_text("\n".join(lines) + "\n")
    cfg = {
        "name": "Parcel (sample)",
        "language": "python",
        "roots": ["."],
        "fold_below": 2,
        "component_depth": 2,
        "bands": [{"name": n, "color": c} for n, c in BANDS],
        "allow": ALLOW,
    }
    cfg["place"] = [{"prefix": f"parcel.{c}", "band": b} for c, b in sorted({(c, b) for b, c in mods.values()})]
    (dest / "layers.json").write_text(json.dumps(cfg, indent=2) + "\n")
    print(f"{len(mods)} modules, {sum(len(v) for v in imports.values())} imports")


if __name__ == "__main__":
    main()
