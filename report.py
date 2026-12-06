import csv,json,hashlib
from pathlib import Path
def write_csv(path,rows,fields):
 with open(path,"w",newline="",encoding="utf-8-sig") as f:
  w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(rows)
def digest(path): return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def snapshot(out,files):
 Path(out).mkdir(parents=True,exist_ok=True)
 (Path(out)/"run_manifest.json").write_text(json.dumps({"inputs":{str(f):digest(f) for f in files}},indent=2),encoding="utf-8")

