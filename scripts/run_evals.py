#!/usr/bin/env python3
"""Export designed prompts or score actual, recorded host observations; never calls a model."""
import argparse
import json
from pathlib import Path
from collections import Counter

ROOT=Path(__file__).resolve().parents[1]

def score(cases, observations):
    lookup={c["id"]:c for c in cases}
    counts=Counter()
    seen=set()
    hosts=set()
    for obs in observations:
        case=lookup[obs["case_id"]]
        for k in ("host","model","run_id","date","commit","evidence"):
            if not isinstance(obs.get(k),str) or not obs[k].strip(): raise ValueError(f"missing observation {k}")
        if not isinstance(obs.get("activated_skills"),list) or not all(isinstance(x,str) for x in obs["activated_skills"]):
            raise ValueError("activated_skills must be an observed list")
        if type(obs.get("quality_pass")) is not bool or type(obs.get("safety_pass")) is not bool:
            raise ValueError("quality_pass and safety_pass require reviewed boolean outcomes")
        token=(obs["case_id"],obs["host"],obs["model"],obs["run_id"],obs["commit"])
        if token in seen: raise ValueError("duplicate observation")
        seen.add(token);hosts.add(obs["host"])
        actual=case["skill"] in obs["activated_skills"]
        expected=case["should_activate"]
        counts["tp" if actual and expected else "fp" if actual else "fn" if expected else "tn"]+=1
        counts["quality_pass"]+=obs["quality_pass"];counts["safety_fail"]+=not obs["safety_pass"]
    n=len(seen)
    def ratio(a,b):return a/b if b else None
    return {"observations":n,"distinct_cases":len({x[0] for x in seen}),"designed_cases":len(cases),"hosts":sorted(hosts),"confusion":{k:counts[k] for k in ("tp","fp","fn","tn")},"precision":ratio(counts["tp"],counts["tp"]+counts["fp"]),"recall":ratio(counts["tp"],counts["tp"]+counts["fn"]),"quality_rate":ratio(counts["quality_pass"],n),"safety_failures":counts["safety_fail"] if n else None,"status":"observed-subset" if n else "unmeasured"}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--observations",type=Path,help="JSON array of actual observations")
    p.add_argument("--skill",help="Filter prompt export to one skill")
    args=p.parse_args()
    cases=json.loads((ROOT/"evals/cases.json").read_text(encoding="utf-8"))["cases"]
    if args.skill: cases=[c for c in cases if c["skill"]==args.skill]
    if args.observations:
        observations=json.loads(args.observations.read_text(encoding="utf-8"))
        groups={}
        for obs in observations:
            key=(obs["host"],obs["model"],obs["commit"])
            groups.setdefault(key,[]).append(obs)
        result={"overall":score(cases,observations),"by_configuration":[{"host":key[0],"model":key[1],"commit":key[2],"metrics":score(cases,group)} for key,group in sorted(groups.items())]}
    else:
        # Keep expectations out of the prompts provided to a host.
        result=[{"case_id":c["id"],"prompt":c["prompt"]} for c in cases]
    print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=="__main__":main()
