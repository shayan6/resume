import json, re, sys, datetime as dt
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

BASE = sys.argv[1]
OUT = sys.argv[2]

EUREMOTE = set("4488401898,4488953539,4478786035,4212021602,4196512818,4489982650,3866967890,4283029079,4470313993,4496262387,4474727450,4498145273,4486760307,4479140325".split(","))
SKIP_TOP10 = {"4487902053"}  # mid-level twin of the senior Fincrime Reporting role

BULLETS = [
    ("C1", "Coolbet", "Enabled bonus and real-money balances to be tracked and wagered independently for millions of players across 15+ markets by implementing a separated-balance wallet architecture in Node.js, TypeScript and SQL."),
    ("C2", "Coolbet", "Scaled the platform to 200+ providers across 15+ markets by building the services, scheduled tasks and Kafka consumers behind wallets, bonuses, wagering tools, autopayout, reconciliation and payments."),
    ("C3", "Coolbet", "Delivered reliable, real-time processing for millions of financial transactions by building Kafka consumers, Redis caching and Elasticsearch indexing for wallet and payment events."),
    ("C4", "Coolbet", "Automated player payouts and transaction reconciliation for a platform serving millions of users by building autopayout and reconciliation services that match platform transactions to provider records."),
    ("C5", "Coolbet", "Moved 2-3M user accounts and their full transaction history from on-premise to cloud, preserving data integrity with minimal disruption, as part of the platform migration team."),
    ("C6", "Coolbet (confirm)", "Gave risk teams one view of suspicious activity across multiple markets and currencies by designing and building an internal fraud-detection dashboard."),
    ("C7", "Coolbet", "Gave internal teams self-serve tools for a platform with millions of users by building React, TypeScript and Redux dashboards on Node.js and SQL APIs."),
    ("F1", "Folio3", "Delivered integration and customization projects on Amazon, Salesforce, Shopify, WooCommerce and eBay by leading a 5-engineer team through code and design reviews and client requirements sessions."),
    ("F2", "Folio3", "Migrated 300,000+ users and millions of transactions from on-premise to cloud by building custom migration tools."),
    ("F3", "Folio3", "Turned remote and on-site client sessions into functional and design specifications that guided each implementation."),
    ("T1", "Techify", "Helped an early-stage startup expand to 3 cities within a year, shipping 22+ projects to production, by building and deploying web applications in React.js, Vue.js and PHP."),
    ("T2", "Techify", "Maintained 99.9% uptime for client systems, beating client expectations, by administering and tuning servers and virtual machines."),
    ("T3", "Techify", "Sped up data- and processing-heavy jobs by rewriting them as optimized automation scripts."),
    ("Z1", "TEZ Financial", "Saved approximately PKR 10M in fraud losses by building the Tez verification portal with a fraud-analysis algorithm."),
    ("Z2", "TEZ Financial", "Removed manual reconciliation work for the finance team by automating the matching of financial transactions against bank statements."),
    ("Z3", "TEZ Financial", "Gave the marketing team self-serve data access by building a custom query portal and automated reports with React.js, Node.js and PHP."),
]
BUL = {b[0]: b for b in BULLETS}

PICKS = {
    "FS":   ["C1", "C2", "C7", "C5", "F1", "F2", "T1", "Z1"],
    "BE":   ["C2", "C3", "C1", "C4", "C5", "F2", "F1", "T2", "Z2"],
    "PAY":  ["C1", "C2", "C4", "C3", "F2", "F1", "T1", "Z1", "Z2"],
    "FE":   ["C7", "C1", "C2", "C5", "F1", "T1", "Z3"],
    "LEAD": ["C1", "C2", "C3", "C5", "F1", "F3", "T1", "Z1"],
}
VNAME = {"FS": "Full Stack", "BE": "Backend", "PAY": "Payments / Fintech", "FE": "Frontend", "LEAD": "Tech Lead / Staff"}
SKILL_NAME = {"Event-driven": "Event-driven architecture"}
HEAD_SKILLS = ["TypeScript", "Node.js", "React", "Kafka", "SQL", "PostgreSQL", "Redis", "AWS", "Kubernetes", "GraphQL", "Next.js", "Vue.js", "Elasticsearch", "Microservices"]
EXTRA = ["TypeScript", "Node.js", "React", "SQL", "PostgreSQL", "Redis", "Kafka", "Elasticsearch", "Docker", "Kubernetes", "AWS", "REST APIs", "CI/CD", "Git"]
EXTRA_FE = ["TypeScript", "React", "Redux", "Next.js", "JavaScript", "HTML5", "CSS3", "Node.js", "REST APIs", "SQL", "Docker", "CI/CD", "Git"]


def clean_title(t):
    t = re.sub(r"\s*\((?:[fmwdxhn]/[fmwdxhn](?:/[fmwdxhn])?|all genders|all humans|H/F|F/H|M/F|m/z)\)", "", t, flags=re.I)
    t = re.sub(r"\s*-\s*(EU|EMEA)$", "", t)
    t = re.sub(r"\s*\(Tallinn\)$", "", t)
    return t.strip()


def joinand(xs):
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]


def summary(v, matched, dom):
    if v in ("PAY", "BE"):
        pri = ["Node.js", "TypeScript", "Kafka", "SQL", "PostgreSQL", "Redis", "Microservices", "AWS", "Kubernetes"]
        top = [s for s in pri if s in matched]
        defaults = ["Node.js", "TypeScript", "Kafka"]
    elif v == "FE":
        pri = ["React", "TypeScript", "Next.js", "Vue.js", "JavaScript", "Node.js", "GraphQL"]
        top = [s for s in pri if s in matched]
        defaults = ["React", "TypeScript", "Node.js"]
    else:
        top = [s for s in matched if s in HEAD_SKILLS]
        defaults = ["TypeScript", "Node.js", "React"]
    for d in defaults:
        if d not in top:
            top.append(d)
    s3 = joinand(top[:3])
    first = {
        "FS": f"Senior full-stack engineer with 7+ years of {s3}, building products for high-traffic iGaming and fintech platforms.",
        "BE": f"Senior backend engineer with 7+ years in {s3}, focused on event-driven transaction systems.",
        "PAY": f"Senior software engineer with 7+ years building payment and wallet systems in {s3} for regulated iGaming and fintech.",
        "FE": f"Senior frontend-focused engineer with 7+ years in {s3}, shipping dashboards and web apps end to end on Node.js APIs.",
        "LEAD": f"Senior software engineer with 7+ years in {s3}, including leading a 5-engineer delivery team.",
    }[v]
    second = {
        "FS": "At Coolbet I build wallet, payment and bonus services used by millions of players across 15+ markets.",
        "BE": "At Coolbet I build Kafka consumers, Redis-backed services and Elasticsearch pipelines for real-time wallet and payment processing across 200+ provider integrations.",
        "PAY": "At Coolbet I build wallet, bonus, wagering, autopayout and reconciliation services across 200+ providers in 15+ markets.",
        "FE": "At Coolbet I build internal React and TypeScript dashboards, and the services behind them, for a platform with millions of users.",
        "LEAD": "At Coolbet I build payment and wallet systems for millions of users; at Folio3 I ran code and design reviews and client requirements sessions.",
    }[v]
    money = {"payments", "wallets", "reconciliation", "ledger", "transactions"}
    if "fraud/risk" in dom and ({"payments", "fintech"} & set(dom)):
        third = "I've also built fraud tooling, from a verification portal that saved about PKR 10M to an internal fraud-detection dashboard."
    elif money & set(dom) and v != "PAY":
        third = "My payments work covers wallets, payouts and reconciliation across 200+ providers."
    elif "iGaming" in dom:
        third = "I know regulated iGaming from the inside: bonus engines, wagering tools and multi-market wallets."
    elif "fintech" in dom:
        third = "I've worked on regulated money flows at both an iGaming operator and a fintech company."
    elif v in ("FS", "BE"):
        third = "I've also worked on two on-premise-to-cloud migrations, of 2-3M and 300K+ users."
    else:
        third = ""
    return " ".join(x for x in [first, second, third] if x)


def skills_line(v, matched, dom):
    out = []
    for s in matched:
        n = SKILL_NAME.get(s, s)
        if n not in out:
            out.append(n)
    for s in (EXTRA_FE if v == "FE" else EXTRA):
        if len(out) >= 14:
            break
        if s not in out:
            out.append(s)
    if v == "PAY":
        out += ["Payment provider integrations", "Reconciliation"]
    return ", ".join(out)


def bullets(v, matched, dom):
    p = list(PICKS[v])
    def add_coolbet(b):
        if b in p:
            return
        cb = [x for x in p if x.startswith("C")]
        if len(cb) >= 5:
            p.remove(cb[-1])
        idx = max(i for i, x in enumerate(p) if x.startswith("C")) + 1
        p.insert(idx, b)
    if "fraud/risk" in dom and ({"payments", "fintech"} & set(dom)):
        add_coolbet("C6")
        if "Z1" not in p:
            p.append("Z1")
    if "Kafka" in matched:
        add_coolbet("C3")
    if "reconciliation" in dom:
        add_coolbet("C4")
        if "Z2" not in p:
            p.append("Z2")
    groups = []
    for pre in "CFTZ":
        g = [x for x in p if x.startswith(pre)]
        if g:
            groups.append(", ".join(g))
    return " · ".join(groups), p


def fit(s):
    return "Strong" if s >= 75 else "Good" if s >= 60 else "Stretch" if s >= 45 else "Weak"


def workplace(jid, w):
    if jid in EUREMOTE:
        return "Remote (EU)"
    return {"Remote EU": "Remote (EU)", "Remote": "Remote", "Hybrid": "Hybrid"}.get(w, "On-site / not stated")


rows = []
for line in open(f"{BASE}/scored.txt", encoding="utf-8"):
    line = line.rstrip("\n")
    if not line:
        continue
    f = line.split("|")
    assert len(f) == 13, (len(f), line)
    jid, title, co, loc, date, score, v, matched, dom, gaps, flags, work, yrs = f
    matched = [x for x in matched.split(",") if x]
    dom = [x for x in dom.split(",") if x]
    gaps = [("Python" if g == "Python (primary)" else g) for g in gaps.split(",") if g]
    if jid.startswith("IND:"):
        src, link, key = "Indeed", "https://to.indeed.com/" + jid[4:], jid
    else:
        src, link, key = "LinkedIn", f"https://www.linkedin.com/jobs/view/{jid}", jid
    bl, picks = bullets(v, matched, dom)
    rows.append(dict(
        id=key, score=int(score), fit=fit(int(score)), title=title, co=co, loc=loc,
        work=workplace(jid, work), date=dt.date.fromisoformat(date), link=link, src=src,
        variant=VNAME[v], vcode=v, headline=clean_title(title), summary=summary(v, matched, dom),
        skills=skills_line(v, matched, dom), bullets=bl, picks=picks, dom=", ".join(dom),
        gaps=", ".join(gaps), flags=flags.replace(";", "; "),
    ))

rows.sort(key=lambda r: (-r["score"], r["date"].toordinal() * -1))
top10, seen = [], set()
for r in rows:
    if r["id"] in SKIP_TOP10:
        continue
    if len(top10) < 10:
        top10.append(r)
for r in rows:
    r["top10"] = r in top10

unscored = []
for line in open(f"{BASE}/unscored.txt", encoding="utf-8"):
    line = line.rstrip("\n")
    if not line:
        continue
    f = line.split("|")
    assert len(f) == 5, line
    unscored.append(dict(id=f[0], title=f[1], co=f[2], loc=f[3], date=dt.date.fromisoformat(f[4])))
unscored.sort(key=lambda r: r["date"], reverse=True)

HDR = PatternFill("solid", fgColor="F3F3F3")
wb = Workbook()
ws = wb.active
ws.title = "Job matches"
n_strong = sum(r["score"] >= 75 for r in rows)
n_good = sum(60 <= r["score"] < 75 for r in rows)
ws["A1"] = f"{len(rows)} scored jobs (Estonia + remote EU), posted 3 Nov - 3 Dec 2026: {n_strong} strong, {n_good} good"
ws["A1"].font = Font(bold=True, size=12)
ws["A2"] = "Score = keyword fit with your CV out of 100: stack 40, domain 20, title 20, location 10, experience 10, minus 25 for a different main language and 15 for a required local language. Bullet IDs refer to the Bullet bank sheet."
hdr = ["Score", "Fit", "Job title", "Company", "Location", "Workplace", "Posted", "Link", "Source", "CV variant", "CV headline", "Tailored summary", "Skills line", "Bullet picks", "Domain overlap", "Gaps to address", "Flags", "Full tailored CV"]
for c, h in enumerate(hdr, 1):
    cell = ws.cell(row=4, column=c, value=h)
    cell.fill = HDR
for i, r in enumerate(rows, 5):
    vals = [r["score"], r["fit"], r["title"], r["co"], r["loc"], r["work"], r["date"], None, r["src"], r["variant"], r["headline"], r["summary"], r["skills"], r["bullets"], r["dom"], r["gaps"], r["flags"], "Writing..." if r["top10"] else ""]
    for c, val in enumerate(vals, 1):
        ws.cell(row=i, column=c, value=val)
    ws.cell(row=i, column=8, value=f'=HYPERLINK("{r["link"]}","Open")')
    ws.cell(row=i, column=7).number_format = "d mmm yyyy"
    for c in (12, 13, 14):
        ws.cell(row=i, column=c).alignment = Alignment(wrap_text=True, vertical="top")
widths = [7, 9, 42, 22, 22, 17, 12, 8, 9, 17, 40, 70, 48, 30, 26, 30, 26, 16]
for c, w in enumerate(widths, 1):
    ws.column_dimensions[get_column_letter(c)].width = w
ws.freeze_panes = "D5"

wb2 = wb.create_sheet("Bullet bank")
wb2["A1"] = "Send-ready XYZ bullets (unverified metrics removed). Paste the IDs a job row lists, in that order."
wb2["A1"].font = Font(bold=True)
for c, h in enumerate(["ID", "Employer", "Bullet"], 1):
    wb2.cell(row=3, column=c, value=h).fill = HDR
for i, (bid, emp, txt) in enumerate(BULLETS, 4):
    wb2.cell(row=i, column=1, value=bid)
    wb2.cell(row=i, column=2, value=emp)
    wb2.cell(row=i, column=3, value=txt).alignment = Alignment(wrap_text=True, vertical="top")
wb2.column_dimensions["A"].width = 6
wb2.column_dimensions["B"].width = 18
wb2.column_dimensions["C"].width = 110
wb2.freeze_panes = "A4"

ws3 = wb.create_sheet("Remote EU - not scored")
ws3["A1"] = f"{len(unscored)} more remote-EU postings with matching titles (posted 3 Nov - 3 Dec 2026), not yet scored: LinkedIn rate-limited the scan"
ws3["A1"].font = Font(bold=True)
for c, h in enumerate(["Job title", "Company", "Location", "Posted", "Link"], 1):
    ws3.cell(row=3, column=c, value=h).fill = HDR
for i, r in enumerate(unscored, 4):
    ws3.cell(row=i, column=1, value=r["title"])
    ws3.cell(row=i, column=2, value=r["co"])
    ws3.cell(row=i, column=3, value=r["loc"])
    ws3.cell(row=i, column=4, value=r["date"]).number_format = "d mmm yyyy"
    ws3.cell(row=i, column=5, value=f'=HYPERLINK("https://www.linkedin.com/jobs/view/{r["id"]}","Open")')
for c, w in enumerate([60, 30, 24, 12, 8], 1):
    ws3.column_dimensions[get_column_letter(c)].width = w
ws3.freeze_panes = "A4"

wb.save(OUT)
json.dump([dict(id=r["id"], title=r["title"], headline=r["headline"], co=r["co"], loc=r["loc"], work=r["work"], score=r["score"], vcode=r["vcode"], summary=r["summary"], skills=r["skills"], picks=r["picks"], gaps=r["gaps"], link=r["link"]) for r in top10], open(f"{BASE}/top10.json", "w"), indent=1, ensure_ascii=False)
print(len(rows), "scored;", len(unscored), "unscored;", n_strong, "strong;", n_good, "good")
for r in top10:
    print(r["score"], r["title"], "|", r["co"])
