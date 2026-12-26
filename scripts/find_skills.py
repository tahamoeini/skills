#!/usr/bin/env python3
"""Shortlist skill packages from curated registry terms; does not decide activation."""
import argparse
import json
import re
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
STOP={"a","an","and","as","at","by","for","from","in","is","it","of","on","or","the","to","use","with"}

def tokens(text):
    return set(re.findall(r"[^\W_]+",str(text).casefold(),flags=re.UNICODE))-STOP

def rank(records,query="",category=None,intent="task",tags=None):
    q=tokens(query); wanted={t.casefold() for t in (tags or [])};out=[]
    for r in records:
        if category and r.get("category","").casefold()!=category.casefold(): continue
        record_tags=tokens(" ".join(r.get("tags",[])))
        if wanted and not wanted.issubset(record_tags): continue
        name=tokens(r["skill_id"]); desc=tokens(r["description"]); cats=tokens(r["category"])
        syn=tokens(" ".join(r.get("synonyms",[])))
        aliases=tokens(" ".join(r.get("aliases",[])))
        terms=tokens(" ".join(r.get("tool_terms",[])))
        if intent=="tool": fields={"tool_terms":terms,"synonyms":syn}
        else: fields={"skill_id":name,"aliases":aliases,"description":desc,"category":cats,"tags":record_tags,"synonyms":syn}
        weights={"skill_id":4,"aliases":4,"description":2,"category":1,"tags":3,"synonyms":2,"tool_terms":4}
        matches={k:sorted(q&v) for k,v in fields.items() if q&v}
        score=sum(weights[k]*len(v) for k,v in matches.items())
        if q and score==0: continue
        caution=[]
        for neg in r.get("negative_triggers",[]):
            nt=tokens(neg)
            if q and len(q)>1 and q.issubset(nt): caution.append(neg)
        if caution: score=max(0,score-2)
        denom=max(1,len(q));coverage=len(set(t for v in matches.values() for t in v))/denom
        band="strong lexical overlap" if coverage>=0.75 and score>=4 else "partial lexical overlap" if score else "category match"
        out.append({"skill_id":r["skill_id"],"description":r["description"],"category":r["category"],"version":r["version"],"score":score,"relevance_band":band,"matched_terms":matches,"negative_trigger_cautions":caution,"related_skills":r.get("related_skills",[])})
    return sorted(out,key=lambda x:(-x["score"],x["skill_id"]))

def main():
    if hasattr(sys.stdout,"reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8",errors="backslashreplace")
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--query",default="",help="English or Persian task/tool terms");p.add_argument("--category");p.add_argument("--tag",action="append",default=[]);p.add_argument("--intent",choices=("task","tool"),default="task");p.add_argument("--limit",type=int,default=5);p.add_argument("--list-categories",action="store_true");a=p.parse_args()
    if a.limit<1:p.error("--limit must be positive")
    registry=json.loads((ROOT/"skills/REGISTRY.json").read_text(encoding="utf-8"));records=registry["skills"]
    if a.list_categories: print(json.dumps(sorted({r["category"] for r in records}),ensure_ascii=False,indent=2));return 0
    if not a.query and not a.category and not a.tag:p.error("provide --query, --category, --tag, or --list-categories")
    if a.query and not tokens(a.query):p.error("provide meaningful task or tool keywords")
    result=rank(records,a.query,a.category,a.intent,a.tag)[:a.limit]
    print(json.dumps({"method":"curated lexical shortlist; not semantic ranking or an activation decision","intent":a.intent,"candidates":result},ensure_ascii=False,indent=2));return 0
if __name__=="__main__":raise SystemExit(main())
