import argparse,json,csv,sys
from pathlib import Path
from .pricing import tau,model_future,leg_pnl
from .scenarios import core_scenarios,core_count,INDICES,TENORS
from .sizing import max_scale,integer_packages
from .report import snapshot,write_csv
def load(p): return json.loads(Path(p).read_text(encoding="utf-8"))
def run(args):
 m=load(args.market); sc=load(args.scenarios); st=load(args.strategies); out=Path(args.out); out.mkdir(parents=True,exist_ok=True); snapshot(out,[args.market,args.scenarios,args.strategies])
 if args.command=="core-count": print("Core scenarios:",core_count(sc)); return
 legs=[]
 if args.strategy:
  for i,t,lots in st["templates"][args.strategy]["legs"]: legs.append((i,t,int(lots*args.lots)))
 else: legs=[(args.index,args.tenor,args.lots)]
 scenarios=list(core_scenarios(sc))
 # keep representative scenarios for usable CLI; explicit cap protects runtime
 if len(scenarios)>args.max_scenarios: scenarios=scenarios[:args.max_scenarios]
 results=[]
 for x in scenarios:
  total=0; legrows=[]
  for idx,tenor,lots in legs:
   dat=m["contracts"][idx][tenor]; spot=m["indices"][idx]["spot"]; b=m["indices"][idx]["borrow"]; t=tau(m["valuation_date"],dat["expiry"]); base=dat["price"]; mode=x["mode"][INDICES.index(idx)]; spotpct=x["spot"][INDICES.index(idx)]/100*mode; bp=x["basis_pp"][INDICES.index(idx)*0+TENORS.index(tenor)]/10000*mode
   stressed=base+(model_future(spot*(1+spotpct),b-bp,t)-model_future(spot,b,t)); pnl=leg_pnl(1,lots,m["indices"][idx]["multiplier"],stressed,base); total+=pnl; legrows.append((idx,tenor,lots,pnl))
  usd=total/m["fx_usdcny"]; results.append({"scenario":x["name"],"pnl_cny":total,"pnl_usd":usd,"stress_loss_usd":max(0,-usd)})
 results.sort(key=lambda z:z["stress_loss_usd"],reverse=True); write_csv(out/"scenarios.csv",results,list(results[0]))
 print(f"Scenarios run: {len(results)} (core universe={core_count(sc)}); FX={m['fx_usdcny']} CNY/USD; outputs={out}")
 for r in results[:10]: print(f"{r['scenario']}: loss USD {r['stress_loss_usd']:.2f} / CNY {r['stress_loss_usd']*m['fx_usdcny']:.2f}")
 if args.command=="reverse":
  unit=max((r["stress_loss_usd"] for r in results),default=0); print("Continuous scale:",max_scale(args.limit,unit),"unit loss USD:",unit)
  best,fail=integer_packages(args.limit,lambda n:unit*n,args.package_cap); print("Verified integer packages:",best,"next failure:",fail)
def main():
 ap=argparse.ArgumentParser(description="A-share index futures stress and reverse sizing")
 ap.add_argument("--market",default="ashare_stress/market.json"); ap.add_argument("--scenarios",default="ashare_stress/scenarios.json"); ap.add_argument("--strategies",default="ashare_stress/strategies.json"); ap.add_argument("--out",default="outputs/run")
 sub=ap.add_subparsers(dest="command",required=True)
 c=sub.add_parser("core-count")
 for name in ("forward","reverse","history"): sub.add_parser(name)
 for q in sub.choices.values():
  q.add_argument("--index",default="IF"); q.add_argument("--tenor",default="M1"); q.add_argument("--lots",type=int,default=1); q.add_argument("--strategy"); q.add_argument("--max-scenarios",type=int,default=5000); q.add_argument("--limit",type=float,default=100000); q.add_argument("--package-cap",type=int,default=10000)
 args=ap.parse_args(); run(args)
if __name__=="__main__": main()

