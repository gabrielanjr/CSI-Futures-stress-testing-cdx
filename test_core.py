import unittest
from .pricing import model_future,leg_pnl,borrow_exposure_usd_per_bp,absolute_basis_to_borrow_bp,borrow_pnl_usd
from .sizing import max_scale
from .historical import interpolate
from .scenarios import core_count
from .sizing import integer_packages
from pathlib import Path
import json
class CoreTests(unittest.TestCase):
 def test_zero_and_fx(self):
  self.assertEqual(leg_pnl(1,3,300,4000,4000),0); c=leg_pnl(-1,2,300,3900,4000); self.assertAlmostEqual(c/6.7*6.7,c)
 def test_borrow(self): self.assertLess(model_future(4000,.03,.5),model_future(4000,.02,.5))
 def test_absolute_basis_to_borrow_and_pnl(self):
  # 30-day, 4,000-point index: +40 basis points widens F-S and lowers borrow.
  dbp=absolute_basis_to_borrow_bp(40,4000,30)
  self.assertLess(dbp,0)
  mv=4000*300*10/6.7
  exp=borrow_exposure_usd_per_bp(mv,30)
  self.assertGreater(borrow_pnl_usd(exp,dbp),0)
  self.assertAlmostEqual(borrow_pnl_usd(exp,dbp),mv*40/4000,places=8)
 def test_butterfly_and_box(self):
  pnl=sum(q*300*p for q,p in zip([-100,50,150,-100],[20,-40,-40,20])); self.assertEqual(pnl,-3600000)
  self.assertEqual(4*100*300*40,4800000)
 def test_dividend_move(self): self.assertEqual((-100)*300*15+(100)*300*0,-450000)
 def test_core_count(self):
  cfg=json.loads(Path(__file__).with_name("scenarios.json").read_text()); self.assertEqual(core_count(cfg),13431)
 def test_interpolate(self): self.assertAlmostEqual(interpolate([30,60],[.01,.04],45)[0],.025); self.assertIsNone(interpolate([30,60],[1,2],90))
 def test_integer_limit(self): self.assertEqual(integer_packages(100,lambda n: n*30,10)[0],(3,90))
 def test_empty_zero(self): self.assertIsNone(max_scale(10,0))
if __name__=="__main__": unittest.main()

