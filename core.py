# Created and owned by Shoukhin.
import json,re
def ident(x):
    if not isinstance(x,str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,127}",x):raise ValueError("invalid identifier")
    return x
def number(x,lo=0,hi=10**12):
    if type(x) is not int or not lo<=x<=hi:raise ValueError("invalid number")
    return x
def items(x,limit=10000):
    if not isinstance(x,list) or len(x)>limit:raise ValueError("invalid list")
    return x
def labels(xs):
    a=[ident(x) for x in items(xs,1000)]
    if len(set(a))!=len(a):raise ValueError("duplicate identifier")
    return set(a)
def run(d):
    p=d["policy"];q=d["request"];allow=labels(p["allow"]);tasks=labels(p["task_classes"]);limit=number(p["max_tokens"],1)
    task=ident(q["task"]);tokens=number(q["tokens"],1);required=labels(q["capabilities"])
    global_issues=[]
    if task not in tasks:global_issues.append("task_not_permitted")
    if tokens>limit:global_issues.append("policy_token_limit")
    seen=set();good=[];denied=[]
    for x in items(d["backends"],1000):
        i=ident(x["id"]);prio=number(x["priority"]);ctx=number(x["context"],1);quota=number(x["remaining_tokens"]);caps=labels(x["capabilities"])
        if i in seen or type(x["healthy"]) is not bool:raise ValueError("invalid backend")
        seen.add(i);reasons=list(global_issues)
        if i not in allow:reasons.append("backend_not_allowlisted")
        if not x["healthy"]:reasons.append("unhealthy")
        if ctx<tokens:reasons.append("context_limit")
        if quota<tokens:reasons.append("quota_limit")
        if not required<=caps:reasons.append("missing_capability")
        if reasons:denied.append({"id":i,"reasons":reasons})
        else:good.append((prio,i))
    eligible=[i for p,i in sorted(good)]
    return {"selected":eligible[0] if eligible else None,"eligible":eligible,"denied":sorted(denied,key=lambda x:x["id"]),"policy_issues":global_issues}
