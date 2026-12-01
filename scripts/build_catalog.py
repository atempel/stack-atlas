"""Merge data/sources/*.json into data/catalog.json.

Tools that appear in more than one area file are merged (categories and
integrations are combined). MCP corrections from data/verification/ are applied.
Run from the repository root: python3 scripts/build_catalog.py
"""
import json, glob, re
ALIAS = {"cursor-agent":"cursor","windsurf-cascade":"windsurf","docker-desktop":"docker","google-workspace":"gmail",
 "gcp":"google-cloud","azure":"microsoft-azure","teams":"microsoft-teams","ms-teams":"microsoft-teams","vscode":"vs-code",
 "visual-studio-code":"vs-code","unreal":"unreal-engine","unity-engine":"unity","openai":"openai-api","anthropic":"anthropic-api",
 "chat-gpt":"chatgpt","copilot":"github-copilot","claude-ai":"claude","google-sheets":"google-docs","google-drive":"google-docs",
 "jetbrains":"jetbrains-intellij","intellij":"jetbrains-intellij","intellij-idea":"jetbrains-intellij","pycharm":"jetbrains-pycharm","webstorm":"jetbrains-webstorm","elk":"elastic-elk","elasticsearch":"elastic-elk","k8s":"kubernetes",
 "postgres":"postgresql","itch.io":"itch-io","itchio":"itch-io","steam":"steamworks","figma-dev-mode":"figma-dev-mode"}
order = ["management","design","content","development","devops","qa-architecture","gamedev","ai","additions"]
tools = {}
for name in order:
    for t in json.load(open(f"data/sources/{name}.json")):
        tid = ALIAS.get(t["id"], t["id"])
        if tid in tools:
            ex = tools[tid]
            if t["sub"] not in ex["subs"]: ex["subs"].append(t["sub"])
            ex["integrates"] = list(dict.fromkeys(ex["integrates"] + t["integrates"]))
            continue
        t["id"] = tid
        t["subs"] = [t.pop("sub")]
        tools[tid] = t
# Cross-listings: existing tools that also belong to other categories
for tid, extra in json.load(open("data/sources/cross-listings.json")).items():
    if tid in tools:
        tools[tid]["subs"] += [s for s in extra if s not in tools[tid]["subs"]]
known = set(tools)
# Resolve integration ids through aliases and simple prefix matches
def res(i):
    i = ALIAS.get(i, i)
    if i in known: return i
    for k in known:
        if k.startswith(i + "-") or i.startswith(k + "-"):
            return k
    return None
missing = {}
for t in tools.values():
    out = []
    for i in t["integrates"]:
        r = res(i)
        if r and r != t["id"]: out.append(r)
        elif not r: missing[i] = missing.get(i, 0) + 1
    t["integrates"] = list(dict.fromkeys(out))
# MCP status corrections (checked Dec 2026), plus editors with official MCP client support
import os
LV = {"oficial":2,"comunidade":1,"nenhum":0}
over = {}
for f in sorted(glob.glob("data/verification/verified_*.json")):
    for k, v in json.load(open(f)).items():
        over[k] = v["mcp"]
over.update({"gmail":"oficial","n8n":"oficial","github-actions":"oficial","vs-code":"oficial","cursor":"oficial","windsurf":"oficial","zed":"oficial","warp":"oficial"})
changed = []
for k, v in over.items():
    if k in tools and tools[k]["mcp"] != v:
        changed.append((k, tools[k]["mcp"], v)); tools[k]["mcp"] = v
print("mcp changes:", changed)
json.dump(changed, open("data/verification/mcp-changes.json","w"), ensure_ascii=False)
# Compact output read by the page
out = []
for t in tools.values():
    out.append({"id":t["id"],"n":t["name"],"s":t["subs"],"d":t["desc"]["pt"],"de":t["desc"]["en"] or t["desc"]["pt"],"st":t["stages"],"u":t["uses"]["pt"],"ue":t["uses"]["en"] or t["uses"]["pt"],
                "m":{"oficial":2,"comunidade":1}.get(t["mcp"],0),"ai":1 if t.get("ai") else 0,
                "i":t["integrates"],"p":1 if t.get("popular") else 0})
json.dump(out, open("data/catalog.json","w"), ensure_ascii=False, separators=(",",":"))
print(len(out), "tools; unresolved integrates:", sorted(missing.items(), key=lambda x:-x[1])[:25])
print("edges", sum(len(t["i"]) for t in out))
