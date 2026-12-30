import hashlib
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

import kb


class CatalogTests(unittest.TestCase):
    def setUp(self):
        self.data = kb.load()
        self.index = kb.validate(self.data)

    def test_meter_history_routes(self):
        text = (kb.ROOT / self.index["server.scripting"]["path"]).read_text("utf8")
        target = "<domain>/<address>/<property>/"
        interval = "<startUnixMs>/<endUnixMs>"
        stats = "HomeAutomation.HomeGenie/Config/Modules.StatisticsGet/" + target
        self.assertIn(stats + "TimeRange", text)
        self.assertIn(stats + interval, text)
        self.assertNotIn(stats + "RawData", text)
        self.assertIn("HomeGenie.EventsLogger/" + target + "TimeRange", text)
        self.assertIn("HomeGenie.EventsLogger/" + target + interval, text)
        self.assertIn("DataProcessing.Filters/Series/RawData/" + target + interval, text)

    def test_profiles(self):
        for env in sorted(kb.ENVS):
            keys = kb.resolve(self.index, self.data["core"] + ["environment." + env], env)
            self.assertEqual(keys[:2], self.data["core"])
        for env in ("yot", "panel"):
            keys = kb.resolve(self.index, ["examples.temperature", "widgets.dashboards"], env)
            self.assertEqual(len(keys), len(set(keys)))
            self.assertLess(keys.index("widgets.bindings"), keys.index("examples.temperature"))
            self.assertFalse(any(k.startswith("api.") for k in keys))
        self.assertIn("server.scripting", kb.resolve(self.index, ["examples.lights"], "server"))

    def test_server_pilot_budget(self):
        core = ["core.identity", "core.behavior"]
        self.assertEqual(self.data["core"], core)
        for env, keys, budget in [("server", core, 1200),
                                  ("yot", core + ["widgets.fundamentals"], 2048)]:
            resolved = kb.resolve(self.index, keys + keys, env)
            self.assertEqual(resolved, keys)
            size = sum(len((kb.ROOT / self.index[key]["path"]).read_bytes()) for key in resolved)
            self.assertLessEqual(size, budget)

    def test_wrong_profile(self):
        with self.assertRaisesRegex(ValueError, "unavailable"):
            kb.resolve(self.index, ["api.events"], "panel")

    def test_invalid_dependencies(self):
        for key, dependency, reason in [
                ("homegenie.concepts", "bad.topic", "Unknown"),
                ("homegenie.concepts", "homegenie.modules", "cycle"),
                ("core.identity", "environment.server", "unavailable")]:
            with self.subTest(dependency=dependency):
                self.index[key]["requires"] = [dependency]
                try:
                    with self.assertRaisesRegex(ValueError, reason):
                        kb.validate(self.data)
                finally:
                    self.index[key]["requires"] = []

    def test_duplicate_and_unsafe_paths(self):
        item = self.data["topics"][1]
        for path in ["../README.md", "core/identity.md", "/tmp/file.md", "core/../test.md"]:
            item["path"] = path
            with self.assertRaisesRegex(ValueError, "path"):
                kb.validate(self.data)

    def test_host_bundles(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            archive = kb.package(kb.ROOT, self.data, root / "dist")
            server = root / "assets/build/all/data/ai" / archive.name
            panel = root / "homegenie-plus/src/main/assets/ai-genie" / archive.name
            for path in (server, panel):
                path.parent.mkdir(parents=True)
                path.write_bytes(archive.read_bytes())
            checksum = Path(str(panel) + ".sha256")
            checksum.write_bytes(Path(str(archive) + ".sha256").read_bytes())
            kb.check_bundles(archive, server=root, panel=root)
            for path in (server, panel, checksum):
                with self.subTest(path=path):
                    original = path.read_bytes()
                    path.write_bytes(b"stale")
                    with self.assertRaises(ValueError):
                        kb.check_bundles(archive, server=root, panel=root)
                    path.write_bytes(original)

    def test_release(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            with self.assertRaisesRegex(ValueError, "tag"):
                kb.package(kb.ROOT, self.data, out, "99.99.99")
            self.assertFalse(list(out.iterdir()))
            archive = kb.package(kb.ROOT, self.data, out, self.data["version"])
            content = archive.read_bytes()
            kb.package(kb.ROOT, self.data, out)
            self.assertEqual(content, archive.read_bytes())
            checksum = Path(str(archive) + ".sha256").read_text()
            self.assertEqual(checksum, hashlib.sha256(content).hexdigest() + "  " + archive.name + "\n")
            with ZipFile(archive) as bundle:
                self.assertEqual(set(bundle.namelist()), {"manifest.json"} |
                                 {t["path"] for t in self.index.values()})


if __name__ == "__main__":
    unittest.main()
