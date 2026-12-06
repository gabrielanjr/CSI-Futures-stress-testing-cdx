import itertools
INDICES=("IH","IF","IC","IM"); TENORS=("M1","M2","Q1","Q2")
def core_scenarios(cfg):
    spots=cfg["core_spot_pct"]; levels=cfg["core_basis_level_pp"]; curves=cfg["basis_curve_pp"]; modes=list(cfg["cross_modes"].values())
    # 11*11*(1 + 22*5), with zero-curve cross modes deduplicated
    for si,s in enumerate(spots):
      for li,l in enumerate(levels):
        yield {"name":f"core_spot{si}_level{li}_zero","spot":s,"basis_pp":l,"mode":modes[0]}
        for ci,c in enumerate(curves[1:]):
          for mi,m in enumerate(modes): yield {"name":f"core_{si}_{li}_{ci}_{mi}","spot":s,"basis_pp":[a+b for a,b in zip(l,c)],"mode":m}
def core_count(cfg): return sum(1 for _ in core_scenarios(cfg))

