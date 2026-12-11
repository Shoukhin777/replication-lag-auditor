# Created and owned by Shoukhin.
"""Offline replication checkpoint and observation freshness audit."""
import argparse
import json

def uint(x):
    if type(x) is not int or not 0<=x<=2**63-1:
        raise ValueError("expected nonnegative signed 64-bit integer")
    return x

def observation(x,now):
    if not isinstance(x,dict):raise ValueError("observation object required")
    seq=uint(x.get("sequence"));time=uint(x.get("observed_at"))
    if time>now:raise ValueError("future observation")
    return seq,now-time

def audit(data):
    if not isinstance(data,dict):raise ValueError("object required")
    now=uint(data.get("now"));max_age=uint(data.get("max_age"));max_lag=uint(data.get("max_lag"))
    source,source_age=observation(data.get("source"),now)
    replicas=data.get("replicas")
    if not isinstance(replicas,list) or len(replicas)>10000:raise ValueError("invalid replicas")
    seen=set();rows=[]
    for r in replicas:
        if not isinstance(r,dict):raise ValueError("invalid replica")
        name=r.get("id")
        if not isinstance(name,str) or not name.strip() or name in seen:raise ValueError("invalid or duplicate ID")
        seen.add(name);sequence,age=observation(r,now)
        delta=source-sequence;issues=[]
        if source_age>max_age:issues.append("stale_source")
        if age>max_age:issues.append("stale_replica")
        if delta<0:issues.append("ahead_of_source")
        elif delta>max_lag:issues.append("lag_exceeded")
        rows.append({"id":name,"checkpoint_delta":delta,"observation_age":age,"healthy":not issues,"issues":issues})
    rows.sort(key=lambda r:r["id"])
    return {"source_age":source_age,"source_fresh":source_age<=max_age,"replicas":rows,
            "healthy_count":sum(r["healthy"] for r in rows),"unhealthy_count":sum(not r["healthy"] for r in rows)}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("file");a=p.parse_args()
    try:
        with open(a.file,encoding="utf-8") as f:data=json.load(f)
        print(json.dumps(audit(data),indent=2))
    except (OSError,ValueError):p.error("invalid observation inventory")
if __name__=="__main__":main()
