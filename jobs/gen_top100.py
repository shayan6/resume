import json, os, re, sys, shutil
sys.argv = ["x", "/home/claude/jobs", "/tmp/ignore.xlsx"]
g = {}
exec(open("/home/claude/jobs/build.py", encoding="utf-8").read().split("\nrows = []")[0], g)
c = {}
exec(open("/home/claude/jobs/cvs.py", encoding="utf-8").read().split("\nmanifest = []")[0], c)
from reportlab.platypus import SimpleDocTemplate, Paragraph, ListFlowable, ListItem, KeepTogether
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from pypdf import PdfReader

SRC = "/mnt/user-data/outputs/CVs"
OUT = "/mnt/user-data/outputs/CVs/Top 100"
os.makedirs(OUT, exist_ok=True)
for f in os.listdir(OUT):
    os.remove(os.path.join(OUT, f))

def safe(s):
    s = s.replace("+", " ").replace("&", "and")
    s = re.sub(r"[^\w .\-]", "", s, flags=re.UNICODE)
    return re.sub(r"\s+", " ", s).strip()

existing = {}
for m in json.load(open("cv_manifest.json")) + json.load(open("new_manifest.json")):
    existing.setdefault(str(m["id"]), m["file"])

top = json.load(open("top100.json"))
esc = c["esc"]
res = []
for j in top:
    jid = str(j["id"])
    head = g["clean_title"](j["title"])
    short = re.sub(r"\s*\(.*?\)", "", head).replace("/", " ").replace(" - ", " ").replace(",", "")[:50]
    fn = safe(f"{j['rank']:03d} Shayan Shaikh CV - {j['co'].rstrip('.')[:28]} {short}") + ".pdf"
    path = os.path.join(OUT, fn)
    if jid in existing and os.path.exists(os.path.join(SRC, existing[jid])):
        shutil.copy(os.path.join(SRC, existing[jid]), path)
        kind = "hand-tuned" if jid in {str(m["id"]) for m in json.load(open("cv_manifest.json"))} else "tailored"
    else:
        v, matched, dom = j["v"], list(j["m"]), list(j["dm"])
        summ = g["summary"](v, matched, dom).replace("2-3M", "2–3M")
        sk = g["skills_line"](v, matched, dom)
        _, picks = g["bullets"](v, matched, dom)
        doc = SimpleDocTemplate(path, pagesize=A4, leftMargin=17*mm, rightMargin=17*mm, topMargin=14*mm, bottomMargin=12*mm,
                                title=f"Shayan Shaikh - {head}", author="Shayan Shaikh")
        st = [Paragraph("Shayan Shaikh", c["name_s"]), Paragraph(esc(head), c["head_s"]), Paragraph(c["CONTACT"], c["cont_s"]),
              Paragraph("Summary", c["sec_s"]), Paragraph(esc(summ), c["body_s"]),
              Paragraph("Skills", c["sec_s"]), Paragraph(esc(sk), c["body_s"]), Paragraph("Experience", c["sec_s"])]
        for pre, rt, meta in c["ROLES"]:
            bl = [x for x in picks if x[0] == pre]
            if not bl:
                continue
            items = [ListItem(Paragraph(esc(c["B"][x]), c["body_s"]), leftIndent=12, value="•") for x in bl]
            st.append(KeepTogether([Paragraph(f"<b>{esc(rt)}</b> · {meta}", c["role_s"]),
                                    ListFlowable(items, bulletType="bullet", start="•", leftIndent=12, bulletFontName="LS", bulletFontSize=9)]))
        st += [Paragraph("Education", c["sec_s"]),
               Paragraph("Master's in Computer Science, Muhammad Ali Jinnah University · 2018", c["body_s"]),
               Paragraph("Bachelor's in Computer Science, University of Karachi · 2016", c["body_s"])]
        doc.build(st)
        kind = "generated"
    res.append(dict(rank=j["rank"], id=jid, file=fn, kind=kind, pages=len(PdfReader(path).pages)))
json.dump(res, open("top100_cvs.json", "w"), indent=1, ensure_ascii=False)
from collections import Counter
print(Counter(r["kind"] for r in res), Counter(r["pages"] for r in res), len(set(r["file"] for r in res)))
