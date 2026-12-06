def max_scale(limit_usd, unit_worst_loss):
 if unit_worst_loss<0: raise ValueError("loss must be nonnegative")
 if unit_worst_loss==0: return None
 return limit_usd/unit_worst_loss
def integer_packages(limit_usd, evaluator, cap=100000):
 best=None; fail=None
 for n in range(1,cap+1):
  loss=evaluator(n)
  if loss<=limit_usd: best=(n,loss)
  elif fail is None: fail=(n,loss)
 return best,fail

