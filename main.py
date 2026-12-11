from __future__ import annotations
import argparse, json, re
from pathlib import Path
def tokens(s: str) -> list[str]: return re.findall(r"[a-z0-9]+",s.lower())
def token_f1(prediction: str, reference: str) -> float:
 p=tokens(prediction); r=tokens(reference)
 if not p and not r: return 1.0
 if not p or not r: return 0.0
 from collections import Counter
 common=sum((Counter(p)&Counter(r)).values()); precision=common/len(p); recall=common/len(r)
 return 0.0 if precision+recall==0 else 2*precision*recall/(precision+recall)
def score(prediction: str, reference: str, metric="token_f1") -> float:
 if metric=="exact": return float(prediction.strip().casefold()==reference.strip().casefold())
 if metric=="contains": return float(reference.strip().casefold() in prediction.casefold())
 if metric=="token_f1": return token_f1(prediction,reference)
 raise ValueError("Unknown metric: "+metric)
def evaluate(rows: list[dict], metric="token_f1", threshold=0.7) -> dict:
 results=[]
 for row in rows:
  value=score(str(row["prediction"]),str(row["reference"]),metric)
  results.append({"id":row.get("id"),"score":round(value,4),"passed":value>=threshold})
 return {"metric":metric,"threshold":threshold,"count":len(results),"mean_score":round(sum(x["score"] for x in results)/len(results),4) if results else 0.0,"pass_rate":sum(x["passed"] for x in results)/len(results) if results else 0.0,"results":results}
def read_jsonl(path): return [json.loads(x) for x in Path(path).read_text().splitlines() if x.strip()]
def main():
 p=argparse.ArgumentParser(); s=p.add_subparsers(dest="cmd",required=True); e=s.add_parser("evaluate"); e.add_argument("file"); e.add_argument("--metric",choices=["exact","contains","token_f1"],default="token_f1"); e.add_argument("--threshold",type=float,default=.7); e.add_argument("--output")
 a=p.parse_args(); report=evaluate(read_jsonl(a.file),a.metric,a.threshold); out=json.dumps(report,indent=2); Path(a.output).write_text(out+"\n") if a.output else print(out)
if __name__=="__main__":main()
