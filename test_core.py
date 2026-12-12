# Created and owned by Shoukhin.
import unittest,json,copy
from pathlib import Path
from core import run
E=json.loads(Path(__file__).with_name("example.json").read_text())
class Tests(unittest.TestCase):
    def test_select(self):self.assertEqual(run(E)["selected"],"local-a")
    def test_health(self):self.assertEqual(run(E)["denied"][0]["reasons"],["unhealthy"])
    def test_allowlist(self):
        d=copy.deepcopy(E);d["policy"]["allow"]=[];self.assertIsNone(run(d)["selected"])
    def test_task(self):
        d=copy.deepcopy(E);d["request"]["task"]="other";self.assertIn("task_not_permitted",run(d)["policy_issues"])
    def test_quota(self):
        d=copy.deepcopy(E);d["backends"][0]["remaining_tokens"]=1;self.assertIsNone(run(d)["selected"])
    def test_failover(self):
        d=copy.deepcopy(E);d["backends"][0]["healthy"]=False;d["backends"][1]["healthy"]=True;self.assertEqual(run(d)["selected"],"local-b")
    def test_limit(self):
        d=copy.deepcopy(E);d["request"]["tokens"]=5000;self.assertIsNone(run(d)["selected"])
    def test_duplicate(self):
        d=copy.deepcopy(E);d["backends"]*=2
        with self.assertRaises(ValueError):run(d)
