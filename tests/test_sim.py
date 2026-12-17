import hashlib,json,tempfile,unittest
from pathlib import Path
from src.simulate import generate,write_evidence
class SimulationTests(unittest.TestCase):
    def setUp(self):self.scenario=json.loads(Path("fixtures/scenario.json").read_text())
    def test_sequence(self):
        rows=generate(self.scenario)
        self.assertEqual(len(rows),4)
        self.assertTrue(all(r["synthetic"] for r in rows))
        self.assertEqual([r["timestamp"] for r in rows],sorted(r["timestamp"] for r in rows))
    def test_manifest(self):
        with tempfile.TemporaryDirectory() as d:
            out=Path(d);m=write_evidence(self.scenario,out)
            self.assertEqual(m["timeline_sha256"],hashlib.sha256((out/"timeline.jsonl").read_bytes()).hexdigest())
    def test_external_host_rejected(self):
        self.scenario["steps"][0]["host"]="external.example"
        with self.assertRaises(ValueError):generate(self.scenario)
    def test_unexpected_command_field_rejected(self):
        self.scenario["steps"][0]["command"]="unapproved"
        with self.assertRaises(ValueError):generate(self.scenario)
