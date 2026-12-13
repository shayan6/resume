import json, os, re, sys
sys.argv = ["x", "/home/claude/jobs", "/tmp/ignore.xlsx"]
g = {}
exec(open("/home/claude/jobs/build.py", encoding="utf-8").read().split("\nrows = []")[0], g)
c = {}
exec(open("/home/claude/jobs/cvs.py", encoding="utf-8").read().split("\nmanifest = []")[0].replace('OUT = "/mnt/user-data/outputs/CVs"', 'OUT = "/mnt/user-data/outputs/CVs"'), c)
from reportlab.platypus import SimpleDocTemplate, Paragraph, ListFlowable, ListItem, KeepTogether
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from pypdf import PdfReader

def safe(s):
    s = s.replace("+", " ").replace("&", "and")
    s = re.sub(r"[^\w .\-]", "", s, flags=re.UNICODE)
    return re.sub(r"\s+", " ", s).strip()

out = []
for line in open("/home/claude/jobs/new_rows.txt", encoding="utf-8"):
    f = line.rstrip("\n").split("|")
    if len(f) != 13:
        continue
    jid, title, co, loc, date, score, v, matched, dom, gaps, flags, work, yrs = f
    matched = [x for x in matched.split(",") if x]
    dom = [x for x in dom.split(",") if x]
    head = g["clean_title"](title)
    summ = g["summary"](v, matched, dom).replace("2-3M", "2–3M")
    sk = g["skills_line"](v, matched, dom)
    _, picks = g["bullets"](v, matched, dom)
    short = re.sub(r"\s*\(.*?\)", "", head).replace("/", " ").replace(" - ", " ").replace(",", "")[:55]
    fn = safe(f"Shayan Shaikh CV - {co.rstrip('.')} {short}") + ".pdf"
    path = os.path.join(c["OUT"], fn)
    doc = SimpleDocTemplate(path, pagesize=A4, leftMargin=17*mm, rightMargin=17*mm, topMargin=14*mm, bottomMargin=12*mm,
                            title=f"Shayan Shaikh - {head}", author="Shayan Shaikh")
    esc = c["esc"]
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
    out.append(dict(id=jid, title=title, co=co, loc=loc, date=date, score=int(score), work=work, gaps=", ".join(gaps.split(",")) if gaps else "",
                    flags=flags, file=fn, pages=len(PdfReader(path).pages)))
json.dump(out, open("/home/claude/jobs/new_manifest.json", "w"), indent=1, ensure_ascii=False)
for o in out:
    print(o["pages"], o["file"])
