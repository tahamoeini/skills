#!/usr/bin/env python3
"""Find candidate skill packages by lexical matches; never installs or executes skills."""
import argparse
import json
import re
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
STOP={"a","an","and","as","at","by","for","from","in","is","it","of","on","or","the","to","use","with"}

def tokens(text):
    return set(re.findall(r"[^\W_]+",text.casefold()))-STOP

def rank(records,query="",category=None):
    query_tokens=tokens(query)
    result=[]
    for record in records:
        if category and record["category"].casefold()!=category.casefold():
            continue
        name=tokens(record["skill_id"])
        desc=tokens(record["description"])
        cats=tokens(record["category"])
        tags=tokens(" ".join(record["tags"]))
        overlap=query_tokens & (name|desc|cats|tags)
        if query_tokens and not overlap:
            continue
        score=3*len(query_tokens&name)+2*len(query_tokens&desc)+len(query_tokens&cats)+len(query_tokens&tags)
        result.append({"skill_id":record["skill_id"],"description":record["description"],"category":record["category"],"version":record["version"],"score":score,"matched_terms":sorted(overlap),"negative_triggers":record["negative_triggers"],"related_skills":record["related_skills"]})
    return sorted(result,key=lambda r:(-r["score"],r["skill_id"]))

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--query",default="",help="Task keywords")
    parser.add_argument("--category",help="Exact registry category; case-insensitive")
    parser.add_argument("--limit",type=int,default=5)
    parser.add_argument("--list-categories",action="store_true")
    args=parser.parse_args()
    if args.limit<1:
        parser.error("--limit must be positive")
    records=json.loads((ROOT/"skills/REGISTRY.json").read_text(encoding="utf-8"))["skills"]
    if args.list_categories:
        print(json.dumps(sorted({r["category"] for r in records}),ensure_ascii=True,indent=2));return 0
    if not args.query and not args.category:
        parser.error("provide --query or --category, or --list-categories")
    if args.query and not tokens(args.query):
        parser.error("provide meaningful task keywords")
    result=rank(records,args.query,args.category)[:args.limit]
    print(json.dumps({"method":"lexical shortlist; inspect complete skill and negative triggers before choosing","candidates":result},ensure_ascii=True,indent=2))
    return 0
if __name__=="__main__":
    raise SystemExit(main())
