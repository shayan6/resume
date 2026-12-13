import json, re, os, shutil, sys, datetime as dt
sys.argv = ["x", "/home/claude/jobs", "/tmp/ignore.xlsx"]
g = {}
exec(open("/home/claude/jobs/build.py", encoding="utf-8").read().split("\nrows = []")[0], g)

TODAY = dt.date(2026, 12, 3)
CUTOFF = TODAY - dt.timedelta(days=30)

def pipe_rows(path):
    out = []
    for line in open(path, encoding="utf-8"):
        f = line.rstrip("\n").split("|")
        if len(f) != 13:
            continue
        out.append(f)
    return out

KNOWN_SAL = {"4403606801": "EUR 154K-250K/yr", "4403610719": "EUR 108K-145K/yr", "4403621477": "EUR 154K-250K/yr",
             "4485526038": "USD 60K-100K/yr", "IND:aagt8xgjmq79": ""}
KNOWN_APPLY = json.load(open("/home/claude/jobs/known_apply.json")) if os.path.exists("/home/claude/jobs/known_apply.json") else {}
VERIFIED_ELIG = {"4440839109": "Yes - remote EU", "4483461871": "Yes - global contract (US hours overlap)", "4471965811": "Yes - remote Europe/Middle East",
                 "4481806679": "Yes - remote international", "4494685982": "Yes - remote across Europe", "4484379026": "Yes - EU time zones",
                 "IND:aagt8xgjmq79": "Yes - remote EU", "IND:aacqmv624wbg": "Yes - remote anywhere",
                 "4488401898": "No - on-site Berlin (German work permit)", "4488953539": "Check - listed in Berlin",
                 "4478786035": "No - hybrid Athens", "4212021602": "No - on-site Budapest"}

jobs = {}
def add(j):
    if j["id"] in jobs:
        return
    jobs[j["id"]] = j

# A. previously analyzed (Estonia + EU)
for f in pipe_rows("/home/claude/jobs/scored.txt") + pipe_rows("/home/claude/jobs/new_rows.txt"):
    jid, title, co, loc, date, score, v, matched, dom, gaps, flags, work, yrs = f
    est = bool(re.search(r"Estonia|Tallinn|Tartu", loc))
    base = int(score) - (10 if est or work == "Remote EU" else 4)
    if jid in VERIFIED_ELIG:
        el = VERIFIED_ELIG[jid]
    elif est:
        el = "Yes - Estonia" + ("" if work != "Hybrid" else " (hybrid)")
    elif work == "Remote EU":
        el = "Likely - remote EU"
    else:
        el = "Check"
    wm = {"Remote EU": "Remote", "Remote": "Remote", "Hybrid": "Hybrid"}.get(work, "On-site / not stated")
    if jid in ("4440839109", "4483461871", "4471965811", "4481806679", "4494685982", "4484379026", "IND:aagt8xgjmq79", "IND:aacqmv624wbg"):
        wm = "Remote"
    link = ("https://to.indeed.com/" + jid[4:]) if jid.startswith("IND:") else f"https://www.linkedin.com/jobs/view/{jid}"
    add(dict(id=jid, title=title, co=co, loc=loc, wm=wm, date=date, sal=KNOWN_SAL.get(jid, ""), apply=KNOWN_APPLY.get(jid, link), li=link,
             base=base, v=v, m=[x for x in matched.split(",") if x], dm=[x for x in dom.split(",") if x],
             gaps=[("Python" if x == "Python (primary)" else x) for x in gaps.split(",") if x], flags=flags, el=el, src="Indeed" if jid.startswith("IND:") else "LinkedIn"))

# B. worldwide LinkedIn scrape
W = json.load(open("/home/claude/jobs/ww.json")) if os.path.exists("/home/claude/jobs/ww.json") else []
for r in W:
    jid, title, co, loc, work, date, sal, apply, sc, v, m, dm, gp, fl, elg = r
    est = bool(re.search(r"Estonia|Tallinn|Tartu", loc))
    txt = (elg or "").lower()
    eu_words = re.search(r"europe|\beu\b|emea|european", txt) is not None
    base = int(sc) - (10 if est or (work == "Remote" and eu_words) else 4)
    if est:
        el = "Yes - Estonia"
    elif re.search(r"anywhere|worldwide|any country|outside the u", txt) and not re.search(r"authori[sz]ed to work in the (us|united states|uk)|us-based|based in the (us|united states)|anywhere in the (us|united states|u\.s)", txt):
        el = "Yes - remote anywhere"
    elif re.search(r"European Union|EMEA|Europe", loc) and work == "Remote":
        el = "Likely - remote EU"
    elif re.search(r"United States|, [A-Z]{2}\b|USA|San Francisco|New York|Bay Area|Palo Alto|Mountain View|Chicago|Boston|Salt Lake", loc) or re.search(r"authori[sz]ed to work in the (us|united states)|us-based|anywhere in the (us|united states|u\.s)", txt):
        el = "No - US work authorization"
    elif re.search(r"United Kingdom|England|London|UK", loc):
        el = "No - UK right to work"
    else:
        el = "Check"
    OVR = {"4488036211": "Check - Spain-based remote (UK option needs UK right to work)", "4494698061": "Likely - Spain HQ, team across Europe",
           "4496792041": "Check - UK hybrid; remote considered for strong international candidates", "4490470129": "Yes - worldwide"}
    el = OVR.get(jid, el)
    link = f"https://www.linkedin.com/jobs/view/{jid}"
    ap = link if apply in ("", "EASY") else apply
    add(dict(id=jid, title=title, co=co, loc=loc, wm=work or "Not stated", date=date, sal=sal, apply=ap, li=link,
             base=base, v=v, m=m, dm=dm, gaps=[("Python" if x == "Python (primary)" else x) for x in gp], flags="; ".join(fl), el=el, src="LinkedIn"))

# C. Indeed worldwide (US)
IND = [
 dict(id="IND:aahjzcrvqgcz", title="Senior Software Engineer - Full Stack", co="Med-Metrix", loc="Parsippany-Troy Hills, NJ, USA", wm="On-site / not stated", date="2026-11-30", sal="",
      apply="https://to.indeed.com/aahjzcrvqgcz", base=51, v="FS", m=["TypeScript", "Node.js", "AWS", "Docker", "REST APIs", "CI/CD"], dm=[], gaps=["Angular", "DynamoDB"], flags="", el="No - US work authorization"),
 dict(id="IND:aacbvqwzdrn6", title="Staff Product Engineer, Client Marketing - US (Remote)", co="Luxury Presence", loc="Remote (US)", wm="Remote", date="2026-12-01", sal="USD 220K-250K/yr",
      apply="https://to.indeed.com/aacbvqwzdrn6", base=42, v="LEAD", m=["TypeScript", "Node.js", "React", "PostgreSQL", "AWS"], dm=[], gaps=["LLM agents", "10+ yrs asked"], flags="10+ yrs asked", el="No - US work authorization"),
 dict(id="IND:aa4c6w8jcwsd", title="Senior Software Engineer - Stealth Startup (Founding)", co="Landlord Tools AI", loc="Remote (US only)", wm="Remote", date="2026-11-12", sal="USD 128K-155K/yr",
      apply="https://to.indeed.com/aa4c6w8jcwsd", base=63, v="FS", m=["TypeScript", "JavaScript", "React", "SQL", "AWS", "REST APIs"], dm=["payments", "fintech"], gaps=["LLM agents", "Python"], flags="", el="No - US work authorization"),
]
for j in IND:
    j["li"] = j["apply"]; j["src"] = "Indeed"; add(j)

EL_PTS = lambda e: 10 if e.startswith("Yes") else 7 if e.startswith("Likely") else 4 if e.startswith("Check") else -10
for j in jobs.values():
    j["score"] = max(0, min(100, j["base"] + EL_PTS(j["el"])))

def reasons(j):
    r = []
    core = [s for s in j["m"] if s in ("TypeScript", "Node.js", "React", "Kafka", "Redis", "PostgreSQL", "SQL", "AWS", "Kubernetes", "Elasticsearch", "Microservices", "Event-driven", "GraphQL", "Next.js", "Vue.js", "Docker", "MongoDB", "PHP")]
    if core:
        r.append("Stack overlap: " + ", ".join(core[:6]))
    d = set(j["dm"])
    if d & {"payments", "wallets", "reconciliation", "ledger", "transactions"}:
        r.append("payments/wallet domain like your Coolbet work (200+ providers, 15+ markets)")
    if "iGaming" in d:
        r.append("iGaming domain match (bonus, wagering, wallets)")
    if "fraud/risk" in d and (d & {"payments", "fintech"}):
        r.append("fraud/risk tooling experience (TEZ portal, fraud dashboard)")
    elif "fintech" in d and not (d & {"payments", "wallets"}):
        r.append("fintech background (Coolbet, TEZ)")
    t = j["title"].lower()
    if re.search(r"lead|staff|principal", t):
        r.append("seniority: led a 5-engineer team at Folio3")
    elif "senior" in t or "sr" in t:
        r.append("senior level fits 7+ years")
    if j["el"].startswith("Yes"):
        r.append("you can take it from Estonia")
    return "; ".join(r) + "."

ranked = sorted([j for j in jobs.values() if not (j["date"] and dt.date.fromisoformat(j["date"]) < CUTOFF)], key=lambda j: (-j["score"], j["date"] or ""), reverse=False)
ranked = sorted(ranked, key=lambda j: -j["score"])
EXCLUDE = {"4495188114", "4493897510"}  # equity-only role; already applied
ranked = [j for j in ranked if j["id"] not in EXCLUDE and not re.search(r"marketer|hvac|field engineer|project engineer|technical service|team lead$|analytics engineer|dlp|gtm engineer|linux", j["title"].lower())]
top = ranked[:100]
for i, j in enumerate(top, 1):
    j["rank"] = i
    j["why"] = reasons(j)
json.dump(top, open("/home/claude/jobs/top100.json", "w"), indent=1, ensure_ascii=False)
from collections import Counter
print(len(jobs), "pooled;", len(top), "top; min score", top[-1]["score"], "max", top[0]["score"])
print(Counter(j["el"].split(" - ")[0] for j in top))
for j in top[:12]:
    print(j["rank"], j["score"], j["title"][:50], "|", j["co"], "|", j["el"])
