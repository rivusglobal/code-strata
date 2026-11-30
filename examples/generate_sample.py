"""Generates the sample repo (a fake crumb-shipping web-service monorepo) deterministically.

    python examples/generate_sample.py        # rewrites examples/sample/crumb and layers.json

Edit COMPONENTS / BREAKS, regenerate, then update the golden numbers in tests/test_golden.py.
"""

from __future__ import annotations

import hashlib
import json
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent / "sample"
BANDS = [
    ("edge", "#EDEDEA"),
    ("workflows", "#C9CBCD"),
    ("services", "#A6A9AD"),
    ("domain", "#868A8F"),
    ("adapters", "#6B6F75"),
    ("platform", "#53575D"),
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
        "storefront": "routes_orders routes_standing routes_depots routes_login schemas deps middleware errors paging legacy_shim",
        "opscli": "main commands bake_report seed_data",
        "hooks_in": "card_events van_gps_events sig_check replay_guard",
        "backoffice": "session_ctx dashboard reports audit_view tmp_fix_nov",
    },
    "workflows": {
        "standing_orders": "runner cutoff_clock amend skip_week",
        "dough_planning": "plan batch_sizes proof_times",
        "van_dispatch": "loadout rota_sync handoff",
        "refunds": "intake spoilage_check credit_note",
    },
    "services": {
        "pricing": "engine old_pricing_v2 surcharge promo_codes rounding",
        "ovens": "scheduler heat_map capacity oven_misc",
        "routing": "rate_shop drop_order tracking_sync",
        "sms": "dispatcher templates quiet_hours",
        "accounts": "sessions perms teams",
        "search": "indexer query ranking",
        "vat": "calc regions exempt",
    },
    "domain": {
        "orders": "models lifecycle pricing_rules invariants events",
        "loaves": "product variant bundle allergens",
        "customers": "profile address prefs",
        "depots": "depot van_zones",
        "ledger": "flour_ledger money credits",
    },
    "adapters": {
        "pg": "session orm_base order_repo loaf_repo customer_repo audit_hooks migrations",
        "redis_q": "producer consumer retry dead_letter",
        "card_gateway": "client webhooks idempotency",
        "maps_http": "client route_api geocode",
        "cache": "redis_cache keys ttl",
        "smtp": "sender templates_loader",
        "s3_blob": "blob labels_bucket",
    },
    "platform": {
        "conf": "loader settings secrets",
        "log": "setup handlers context",
        "metrics": "registry timers",
        "util": "dates ids retry text misc_helpers2",
        "tokens": "jwt rotation",
    },
}
# planted rule breaks: importer -> imported. backoffice.session_ctx is the cursed one: five layers import up into it.
BREAKS = [
    ("standing_orders.runner", "backoffice.session_ctx"),
    ("ovens.heat_map", "backoffice.session_ctx"),
    ("orders.lifecycle", "backoffice.session_ctx"),
    ("pg.audit_hooks", "backoffice.session_ctx"),
    ("log.context", "backoffice.session_ctx"),
    ("orders.pricing_rules", "pg.session"),  # domain reaches the database
    ("orders.models", "pg.orm_base"),  # domain model extends the ORM base
    ("storefront.routes_orders", "pg.session"),  # a route handler talks to the DB directly
    ("storefront.routes_login", "pg.session"),
    ("refunds.credit_note", "card_gateway.client"),  # a workflow bypasses the services layer
    ("pricing.old_pricing_v2", "storefront.schemas"),  # a service imports a web schema
    ("customers.profile", "accounts.sessions"),  # domain imports a service
    ("pg.order_repo", "pricing.engine"),  # a repository calls business logic
    ("util.misc_helpers2", "orders.models"),  # the shared toolbox imports a domain model
]
UNRESOLVED = [("routing.tracking_sync", "old_van_tracker.sync"), ("vat.exempt", "legacy_vat.table")]
TYPE_ONLY = {"orders.events": "storefront.schemas"}  # imported under TYPE_CHECKING: must not count as an edge
RELATIVE = {"ovens.capacity": "ovens.scheduler"}  # written as `from . import scheduler`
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
            hub = [x for x in cands if x in ("conf.settings", "log.setup", "util.ids", "ledger.money")]
            t = hub[pick(f"{m}h{k}", len(hub))] if hub and pick(f"{m}hub{k}", 3) else cands[pick(f"{m}t{k}", len(cands))]
            if t != m and t not in imports[m]:
                imports[m].append(t)
    for a, b in BREAKS:
        assert a in mods and b in mods, (a, b)
        imports[a].append(b)

    for m, t in RELATIVE.items():
        if t not in imports[m]:
            imports[m].append(t)
    out = dest / "crumb"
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
            lines.append(f"from . import {tn}" if RELATIVE.get(m) == t else f"from crumb.{tc} import {tn}")
        for a, b in UNRESOLVED:
            if a == m:
                lines.append(f"from crumb.{b.split('.')[0]} import {b.split('.')[1]}")
        if m in TYPE_ONLY:
            tc, tn = TYPE_ONLY[m].split(".")
            lines[:2] = ["from typing import TYPE_CHECKING", "", f"if TYPE_CHECKING:", f"    from crumb.{tc} import {tn}", "", lines[0]]
        used = [t.split(".")[1] for t in targets]
        lines += ["", "", f"def run() -> list:", f"    return [{', '.join(f'{u}.run' for u in used)}]" if used else "    return []"]
        (out / comp / f"{name}.py").write_text("\n".join(lines) + "\n")
    cfg = {
        "name": "Crumb Wholesale (sample)",
        "language": "python",
        "roots": ["."],
        "fold_below": 2,
        "component_depth": 2,
        "bands": [{"name": n, "color": c} for n, c in BANDS],
        "allow": ALLOW,
    }
    cfg["place"] = [{"prefix": f"crumb.{c}", "band": b} for c, b in sorted({(c, b) for b, c in mods.values()})]
    (dest / "layers.json").write_text(json.dumps(cfg, indent=2) + "\n")
    print(f"{len(mods)} modules, {sum(len(v) for v in imports.values())} imports")


if __name__ == "__main__":
    main()
