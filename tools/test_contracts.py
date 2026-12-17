import json
import unittest
from xml.sax.saxutils import unescape

import contracts


class ContractTests(unittest.TestCase):
    def test_examples(self):
        data = contracts.load()
        definitions = {t["name"]: t["parameters"] for t in data["tools"]}
        fixture = json.loads((contracts.SOURCE / "cases.json").read_text(encoding="utf-8"))
        cases = fixture["cases"]
        self.assertEqual(set(definitions), {c["name"] for c in cases if not c.get("invalid")})
        for case in cases:
            with self.subTest(case=case):
                args = case["args"]
                spec = definitions[case["name"]]
                valid = (set(spec["required"]) <= args.keys() <= spec["properties"].keys()
                         and all(isinstance(value, str) for value in args.values()))
                self.assertEqual(valid, not case.get("invalid"))
                if "result" in case:
                    self.assertEqual(args["id"], fixture["module"]["id"])
                    if case["result"].get("present"):
                        key = case["result"]["key"]
                        self.assertEqual(case["result"]["value"], fixture["module"]["parameters"][key])

    def test_exports(self):
        files = contracts.render()
        java = files["panel/GenieContract.java"]
        server = unescape(files["server/contract.cs.txt"])
        chat = json.loads(files["server/default_chat_prompt.json"])
        # Decode the actual exported data, including string escaping in both languages.
        def java_value(key):
            line = next(line for line in java.splitlines() if f"String {key} = " in line)
            return json.loads(line.split(" = ", 1)[1][:-1])

        def csharp_value(key):
            source = server.split(f'{key} = JObject.Parse(@"', 1)[1].split('");', 1)[0]
            return json.loads(source.replace('""', '"'))

        self.assertEqual(json.loads(java_value("NOTES")), csharp_value("ParameterNotes"))
        self.assertIn("Status.Level", csharp_value("ParameterNotes"))
        self.assertIn("Status.ColorHsb", csharp_value("ParameterNotes"))
        schemas = csharp_value("Schemas")
        tools = json.loads(java_value("TOOLS"))
        extra = contracts.load()["panelTools"]
        self.assertEqual([t["name"] for t in extra], ["list_schedules", "get_schedule", "list_schedule_occurrences",
                         "save_schedule", "set_schedule_enabled", "delete_schedule"])
        self.assertEqual(tools[-len(extra):], extra)
        tools = tools[:-len(extra)]
        self.assertEqual(list(schemas), [tool["name"] for tool in tools])
        for tool in tools:
            name = tool["name"]
            schema = tool["parameters"]
            self.assertEqual(schemas[name]["fields"], list(schema["properties"]))
            self.assertEqual(schemas[name]["required"], schema["required"])
            for field, info in schema["properties"].items():
                self.assertEqual(chat["tools"][name][field], info["description"])
        self.assertIn(chat["devices_shared"], java_value("ANSWER"))
        self.assertIn(chat["instructions"], java_value("ANSWER"))
        self.assertIn(contracts.prompt("bindings"), java_value("COMPONENT"))
        self.assertIn(contracts.prompt("bindings"), files["server/default_widget_objective_prompt.md"])
        for prompt in (java_value("COMPONENT"), files["server/default_widget_objective_prompt.md"]):
            self.assertIn("Standalone dashboard games", prompt)
            self.assertIn("100% width and height", prompt)
        self.assertIn("extends ControllerInstance", java_value("COMPONENT"))
        self.assertNotIn("panel.", files["server/default_widget_objective_prompt.md"])


if __name__ == "__main__":
    unittest.main()
