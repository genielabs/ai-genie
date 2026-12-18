import json
import unittest

import kb
from lookup import Index


class LookupTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = kb.load()
        cls.server = Index(kb.ROOT, cls.catalog, "server")

    def test_silent_write_retrieves_the_documented_method(self):
        queries = [
            "parameter update without emitting an event",
            "silent, parameter; update",
            "update / parameter / silently",
            json.dumps(["silent", "update", "parameter"]),
            json.dumps({"search_terms": ["parameter", "silent", "update"]}),
        ]
        for query in queries:
            with self.subTest(query=query):
                hit = self.server.lookup(query)[0]
                self.assertEqual(hit["topic"], "server.scripting")
                self.assertIn('Program.Parameter("name").Value', hit["text"])

    def test_option_lookup_explains_setup_callback(self):
        hits = self.server.lookup("Program.AddOption configuration option")
        self.assertTrue(any("Program.Setup" in hit["text"] and "AddOption" in hit["text"] for hit in hits))

    def test_portable_widget_assets(self):
        for env in ("yot", "panel"):
            hits = Index(kb.ROOT, self.catalog, env).lookup("portable widget assets this.resource")
            self.assertTrue(any("this.resource(" in hit["text"] for hit in hits), env)

    def test_unmatched_and_empty_input(self):
        for query in ("", "the of", "quasiflux nebula", '{"bad": true}', "a"*513):
            with self.subTest(query=query):
                self.assertEqual(self.server.lookup(query), [])

    def test_protocol_lookup(self):
        hit = self.server.lookup("mqtt publish")[0]
        self.assertEqual(hit["topic"], "api.protocols")
        self.assertIn("Publish(", hit["text"])

    def test_environment_filter(self):
        panel = Index(kb.ROOT, self.catalog, "panel")
        allowed = {t["id"] for t in self.catalog["topics"] if "panel" in t["environments"]}
        self.assertTrue(panel.entries)
        self.assertTrue(all(entry[0] in allowed for entry in panel.entries))
        self.assertNotIn("server.scripting", allowed)

    def test_scheduler_topics(self):
        for terms, topic, example in [
            ("enhanced cron solar sunset offset", "automation.enhanced-crontab", "@SolarTimes.Sunset+30"),
            ("scheduler onPrevious onNext", "automation.scheduler-actions", "$$.onPrevious()"),
            ("Scheduling.ListOccurrences", "server.scheduling", "Unix milliseconds"),
            ("Genie Command Request.Execute", "automation.scheduler-actions", "600 seconds"),
        ]:
            with self.subTest(terms=terms):
                matches = self.server.lookup(terms)
                self.assertTrue(any(hit["topic"] == topic and example in hit["text"]
                                    for hit in matches), matches)

    def test_solar_schedule(self):
        hit = self.server.lookup("solar sunset schedule")[0]
        self.assertEqual(hit["topic"], "automation.enhanced-crontab")
        self.assertIn("@SolarTimes.Sunset", hit["text"])


if __name__ == "__main__":
    unittest.main()
