import csv
NODES=(30,60,90,180,270)
def load_rows(path):
 with open(path,encoding="utf-8-sig",newline="") as f: return list(csv.DictReader(f))
def interpolate(nodes, values, dte):
 pairs=sorted(zip(nodes,values))
 if dte<pairs[0][0] or dte>pairs[-1][0]: return None
 for (x0,y0),(x1,y1) in zip(pairs,pairs[1:]):
  if x0<=dte<=x1: return y0+(y1-y0)*(dte-x0)/(x1-x0), (x0,x1)
 return pairs[-1][1],(pairs[-1][0],pairs[-1][0])
def windows(rows,days=1):
 out=[]
 for i in range(len(rows)-days): out.append((rows[i],rows[i+days]))
 return out

