import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from main import token_f1, score, evaluate
class EvalForgeTests(unittest.TestCase):
 def test_perfect_f1(self): self.assertEqual(token_f1("hello world","hello world"),1)
 def test_empty_inputs(self): self.assertEqual(token_f1("", ""),1); self.assertEqual(token_f1("x",""),0)
 def test_aggregate_report(self):
  r=evaluate([{"id":"1","prediction":"yes","reference":"yes"},{"id":"2","prediction":"no","reference":"yes"}],"exact")
  self.assertEqual(r["pass_rate"],.5)
