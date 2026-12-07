import contextlib
import importlib.util
import io
import shutil
import json
import tempfile
import unittest
from pathlib import Path

from code_strata import core, scanners
from code_strata.cli import main
from code_strata.config import ConfigError, load
from code_strata.init import band_stats, draft
from code_strata.scanners import golang, javascript

SAMPLE = Path(__file__).resolve().parent.parent / "examples" / "sample"
REAL = SAMPLE.parent / "real"


def sample_scan():
    cfg = load(SAMPLE / "layers.json", "sample")
    res = scanners.get("python")(SAMPLE, cfg.exclude, cfg.roots, cfg.aliases)
    scan = {
        "modules": res.modules,
        "external": res.external,
        "unresolved": res.unresolved,
        "unresolved_examples": res.unresolved_examples,
    }
    return cfg, res, scan


class GoldenSample(unittest.TestCase):
    def test_scan_counts(self):
        _, res, _ = sample_scan()
        self.assertEqual(len(res.modules), 148)
        self.assertEqual(sum(len(m["imports"]) for m in res.modules.values()), 363)
        self.assertEqual(res.external, 117)
        self.assertEqual(res.unresolved, 2)
        self.assertEqual(
            res.unresolved_examples,
            ["crumb.routing.tracking_sync -> crumb.old_van_tracker.sync", "crumb.vat.exempt -> crumb.legacy_vat.table"],
        )

    def test_type_checking_skipped_and_relative_resolved(self):
        _, res, _ = sample_scan()
        self.assertNotIn("crumb.storefront.schemas", res.modules["crumb.orders.events"]["imports"])
        self.assertIn("crumb.ovens.scheduler", res.modules["crumb.ovens.capacity"]["imports"])

    def test_breaks_by_band_pair(self):
        cfg, _, scan = sample_scan()
        data = core.build_data(scan, cfg)
        self.assertEqual(data["viol"], 14)
        self.assertEqual(data["tot"], 250)
        pairs = {(s, t): n for s, t, n in data["W"]}
        self.assertEqual(
            pairs,
            {
                ("domain", "adapters"): 2,
                ("services", "edge"): 2,
                ("edge", "adapters"): 2,
                ("domain", "services"): 1,
                ("platform", "edge"): 1,
                ("domain", "edge"): 1,
                ("adapters", "edge"): 1,
                ("adapters", "services"): 1,
                ("workflows", "adapters"): 1,
                ("workflows", "edge"): 1,
                ("platform", "domain"): 1,
            },
        )

    def test_cursed_module_is_imported_up_from_five_layers(self):
        _, res, _ = sample_scan()
        into = [m for m, v in res.modules.items() if "crumb.backoffice.session_ctx" in v["imports"]]
        self.assertEqual(len(into), 5)

    def test_allowing_a_pair_removes_its_breaks(self):
        cfg, _, scan = sample_scan()
        allow = {**cfg.allow, "edge": [*cfg.allow["edge"], "adapters"]}
        data = core.build_data(scan, type(cfg)(**{**cfg.__dict__, "allow": allow}))
        self.assertEqual(data["viol"], 12)

    def test_page_is_self_contained_and_neutral(self):
        cfg, _, scan = sample_scan()
        html = core.render(core.build_data(scan, cfg), cfg)
        self.assertNotIn("http://", html.replace("http://www.w3.org", ""))
        self.assertNotIn("<script src", html)
        self.assertIn("Crumb Wholesale (sample)", html)

    def test_hostile_names_cannot_inject(self):
        cfg, _, scan = sample_scan()
        scan["modules"]["crumb.util.__DATA__</script><b>x"] = {"repo": "r", "imports": ["crumb.pg.session"]}
        cfg = type(cfg)(**{**cfg.__dict__, "name": "__DATA__ </script><i>"})
        html = core.render(core.build_data(scan, cfg), cfg)
        self.assertNotIn("</script><b>", html)
        self.assertNotIn("<i>", html)
        self.assertIn("crumb.util.__DATA__\\u003c/script", html)

    def test_unplaced_module_fails_loudly(self):
        cfg, _, scan = sample_scan()
        scan["modules"]["zzz.new"] = {"repo": "x", "imports": []}
        with self.assertRaises(SystemExit) as cm:
            core.build_data(scan, cfg)
        self.assertIn("zzz.new", str(cm.exception))


class RealExample(unittest.TestCase):
    def test_flask_example_numbers(self):
        cfg = load(REAL / "layers.json", "flask")
        scan = json.loads((REAL / "modules.json").read_text())
        data = core.build_data(scan, cfg)
        self.assertEqual((len(scan["modules"]), data["tot"], data["viol"]), (24, 57, 6))
        self.assertEqual({(s, t): n for s, t, n in data["W"]}, {
            ("sansio core", "request handling"): 4,
            ("application", "facade"): 1,
            ("request handling", "application"): 1,
        })


    def test_django_example_numbers(self):
        cfg = load(REAL.parent / "django" / "layers.json", "django")
        scan = json.loads((REAL.parent / "django" / "modules.json").read_text())
        data = core.build_data(scan, cfg)
        self.assertEqual((len(scan["modules"]), data["tot"], data["viol"], scan["unresolved"]), (739, 1657, 63, 0))
        self.assertEqual({(s, t): n for s, t, n in data["W"]}[("contrib apps", "tooling")], 14)


class Generator(unittest.TestCase):
    def test_committed_sample_matches_generator_output(self):
        spec = importlib.util.spec_from_file_location("generate_sample", SAMPLE.parent / "generate_sample.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        with tempfile.TemporaryDirectory() as t:
            mod.main(Path(t))
            fresh = {p.relative_to(t): p.read_bytes() for p in Path(t).rglob("*") if p.is_file()}
        kept = {p.relative_to(SAMPLE): p.read_bytes() for p in SAMPLE.rglob("*") if p.is_file() and "__pycache__" not in p.parts}
        self.assertEqual(fresh, kept)


class Init(unittest.TestCase):
    def test_draft_orders_entry_first_and_places_everything(self):
        _, _, scan = sample_scan()
        d = draft("shop", scan, "python", ["."])
        names = [b["name"] for b in d["bands"]]
        self.assertGreater(len(names), 2)
        with tempfile.TemporaryDirectory() as t:
            p = Path(t) / "layers.json"
            p.write_text(json.dumps(d))
            cfg = load(p, "shop")
        self.assertTrue(all(cfg.band_of(m) for m in scan["modules"]))

    def test_band_stats_account_for_every_module_and_import(self):
        _, _, scan = sample_scan()
        rows = band_stats(draft("shop", scan, "python", ["."]), scan)
        self.assertEqual(sum(r["modules"] for r in rows), 148)
        self.assertEqual(sum(r["sent"] for r in rows), sum(r["received"] for r in rows))
        self.assertGreater(rows[0]["sent"], rows[0]["received"])

    def test_cli_init_prints_the_bands(self):
        with tempfile.TemporaryDirectory() as t, contextlib.redirect_stdout(io.StringIO()) as out:
            main(["init", str(SAMPLE), "--out", str(Path(t) / "layers.json")])
        text = out.getvalue()
        self.assertIn("bands, top (entry) first", text)
        self.assertRegex(text, r"\d+ modules  sends\s+\d+  receives\s+\d+  <- crumb\.")

    def test_cli_init_refuses_to_overwrite(self):
        with self.assertRaises(SystemExit):
            main(["init", str(SAMPLE)])


class MaxBreaks(unittest.TestCase):
    def build(self, *extra):
        with tempfile.TemporaryDirectory() as t:
            main(["build", str(SAMPLE), "--out", str(Path(t) / "s.html"), *extra])

    def test_over_the_limit_exits_non_zero(self):
        with self.assertRaises(SystemExit) as cm:
            self.build("--max-breaks", "13")
        self.assertIn("14 breaks", str(cm.exception))

    def test_at_the_limit_and_default_pass(self):
        self.build("--max-breaks", "14")
        self.build()


class BuildOutput(unittest.TestCase):
    def test_build_prints_worst_pairs_and_an_example_import(self):
        with tempfile.TemporaryDirectory() as t, contextlib.redirect_stdout(io.StringIO()) as out:
            main(["build", str(SAMPLE), "--out", str(Path(t) / "s.html")])
        self.assertIn("  domain -> adapters: 2", out.getvalue())
        self.assertIn("e.g. crumb.orders.models -> crumb.pg.orm_base", out.getvalue())


class Page(unittest.TestCase):
    def test_render_embeds_the_graph_and_the_rule(self):
        cfg, _, scan = sample_scan()
        data = core.build_data(scan, cfg)
        html = core.render(data, cfg, {"title": "Crumb"})
        self.assertIn("<title>Crumb · code-strata</title>", html)
        self.assertIn('"viol": 14', html)
        self.assertIn("Each break is one import line", html)
        self.assertNotIn("__DATA__", html)

    def test_every_break_is_listed_with_its_two_modules(self):
        cfg, _, scan = sample_scan()
        data = core.build_data(scan, cfg)
        self.assertEqual(len(data["imps"]) // 2, data["tot"])
        self.assertEqual(data["worst"][0][3].split(" -> ")[0] in scan["modules"], True)


class Config(unittest.TestCase):
    def test_unknown_band_in_allow(self):
        with tempfile.TemporaryDirectory() as t:
            p = Path(t) / "layers.json"
            p.write_text(json.dumps({"bands": [{"name": "a", "color": "#000000"}], "allow": {"a": ["b"]}, "place": []}))
            with self.assertRaises(ConfigError):
                load(p, "x")

    def test_placement_first_match_wins_on_dot_boundary(self):
        cfg = load(SAMPLE / "layers.json", "s")
        self.assertEqual(cfg.band_of("crumb.pg.session"), "adapters")
        self.assertIsNone(cfg.band_of("crumb.pgx.session"))


class JavaScript(unittest.TestCase):
    def test_relative_alias_external_and_unresolved(self):
        with tempfile.TemporaryDirectory() as t:
            r = Path(t)
            (r / "src/ui").mkdir(parents=True)
            (r / "src/lib").mkdir()
            (r / "src/ui/app.ts").write_text(
                "import React from 'react';\nimport { f } from '../lib';\nimport g from '@/lib/g';\n"
                "// import nope from './commented';\nconst m = require('./missing');\n"
            )
            (r / "src/lib/index.ts").write_text("export const f = 1;\n")
            (r / "src/lib/g.js").write_text("export default 2;\n")
            res = javascript.scan(r, [], ["."], {"@/": "src/"})
        self.assertEqual(res.modules["src.ui.app"]["imports"], ["src.lib", "src.lib.g"])
        self.assertEqual((res.external, res.unresolved), (1, 1))

    def test_js_extension_specifier_resolves_to_ts_source(self):
        with tempfile.TemporaryDirectory() as t:
            r = Path(t)
            (r / "src").mkdir()
            (r / "src/app.ts").write_text("import { a } from './lib.js';\nimport { b } from './view.jsx';\n")
            (r / "src/lib.ts").write_text("export const a = 1;\n")
            (r / "src/view.tsx").write_text("export const b = 2;\n")
            res = javascript.scan(r, [], ["."], {})
        self.assertEqual(res.modules["src.app"]["imports"], ["src.lib", "src.view"])
        self.assertEqual(res.unresolved, 0)

    def test_tsconfig_exact_paths_entry_resolves_only_the_exact_specifier(self):
        tsconfig = '{"compilerOptions": {"paths": {"@pkg/core": ["./packages/core/src/index.ts"]}}}'
        with tempfile.TemporaryDirectory() as t:
            r = Path(t)
            (r / "packages/core/src").mkdir(parents=True)
            (r / "packages/app").mkdir()
            (r / "tsconfig.json").write_text(tsconfig)
            (r / "packages/core/src/index.ts").write_text("export const c = 1;\n")
            (r / "packages/app/main.ts").write_text("import { c } from '@pkg/core';\nimport x from '@pkg/core-extra';\n")
            self.assertEqual(javascript.tsconfig_exact(r), {"@pkg/core": "packages/core/src/index.ts"})
            res = javascript.scan(r, [], ["."], {})
        self.assertEqual(res.modules["packages.app.main"]["imports"], ["packages.core.src"])
        self.assertEqual(res.external, 1)

    def test_tsconfig_paths_become_aliases_and_layers_json_wins(self):
        tsconfig = (
            '{\n  // comment with "quotes"\n  "$schema": "https://json.schemastore.org/tsconfig",\n'
            '  "compilerOptions": {\n    "baseUrl": ".",\n    /* block */\n'
            '    "paths": {"@/*": ["./src/*"], "~lib/*": ["src/lib/*",], "exact": ["src/lib/g"], "sdk/*": ["./src/lib/*.ts"]},\n  },\n}\n'
        )
        with tempfile.TemporaryDirectory() as t:
            r = Path(t)
            (r / "src/ui").mkdir(parents=True)
            (r / "src/lib").mkdir()
            (r / "tsconfig.json").write_text(tsconfig)
            (r / "src/ui/app.ts").write_text("import g from '@/lib/g';\nimport f from '~lib/f';\nimport h from 'sdk/h';\nimport x from 'react';\n")
            (r / "src/lib/g.ts").write_text("export default 1;\n")
            (r / "src/lib/f.ts").write_text("export default 2;\n")
            (r / "src/lib/h.ts").write_text("export default 3;\n")
            self.assertEqual(javascript.tsconfig_aliases(r), {"@/": "src", "~lib/": "src/lib", "sdk/": "src/lib"})
            res = javascript.scan(r, [], ["."], {})
        self.assertEqual(res.modules["src.ui.app"]["imports"], ["src.lib.f", "src.lib.g", "src.lib.h"])
        self.assertEqual((res.external, res.unresolved), (1, 0))


class PackageNameAlias(unittest.TestCase):
    def test_matches_the_package_and_its_subpaths_only(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            for rel, text in {"packages/react/index.js": "", "packages/react/jsx.js": "",
                              "app/a.js": "import 'react'; import 'react/jsx'; import 'react-native'"}.items():
                (root / rel).parent.mkdir(parents=True, exist_ok=True)
                (root / rel).write_text(text)
            res = javascript.scan(root, [], ["."], {"react": "packages/react"})
            self.assertEqual(res.modules["app.a"]["imports"], ["packages.react", "packages.react.jsx"])
            self.assertEqual((res.external, res.unresolved), (1, 0))


class PythonByteOrderMark(unittest.TestCase):
    def test_a_file_with_a_byte_order_mark_is_scanned(self):
        with tempfile.TemporaryDirectory() as d:
            Path(d, "a.py").write_text("\ufeffimport b\n", encoding="utf-8")
            Path(d, "b.py").write_text("")
            res = scanners.get("python")(Path(d), [], ["."], {})
            self.assertEqual(res.modules["a"]["imports"], ["b"])


class CssImportInAString(unittest.TestCase):
    def test_a_css_at_import_inside_a_string_is_not_an_import(self):
        self.assertEqual(javascript.specifiers("load('@import \"tailwindcss\";'); import x from './y'"), ["./y"])


class MapConfig(unittest.TestCase):
    def test_a_map_has_no_breaks_and_keeps_every_cross_part_import(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d, "layers.json")
            path.write_text(json.dumps({"map": True, "bands": [{"name": n, "color": "#000000"} for n in "ab"],
                                        "place": [{"prefix": n, "band": n} for n in "ab"]}))
            scan = {"modules": {"a.x": {"imports": ["b.y"]}, "b.y": {"imports": ["a.x"]}}}
            data = core.build_data(scan, load(path, "m"))
            self.assertEqual((data["viol"], data["tot"], data["map"]), (0, 2, True))


class Go(unittest.TestCase):
    LISTING = (
        '{"ImportPath":"ex.com/m/cmd","Module":{"Path":"ex.com/m"},"Imports":["fmt","ex.com/m/store","github.com/x/y"]}\n'
        '{"ImportPath":"ex.com/m/store","Module":{"Path":"ex.com/m"},"Imports":["os"]}\n'
    )

    def test_parse_go_list(self):
        res = golang.parse(self.LISTING, "m", [])
        self.assertEqual(res.modules["cmd"]["imports"], ["store"])
        self.assertEqual((res.external, res.unresolved), (3, 0))

    @unittest.skipUnless(shutil.which("go"), "go toolchain not on PATH")
    def test_real_go_list_on_fixture_module(self):
        root = Path(__file__).resolve().parent / "testdata" / "gomod"
        res = golang.scan(root, [], ["."], {})
        self.assertEqual({m: v["imports"] for m, v in res.modules.items()}, {"cmd": ["store"], "store": ["util"], "util": []})
        self.assertEqual((res.external, res.unresolved), (2, 0))


if __name__ == "__main__":
    unittest.main()
