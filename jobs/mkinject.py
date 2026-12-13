import json, os, re, sys, base64
rank = int(sys.argv[1])
top = {j["rank"]: j for j in json.load(open("/home/claude/jobs/top100.json"))}
j = top[rank]; jid = str(j["id"])
small = {str(m["id"]): m["file"] for m in json.load(open("/home/claude/jobs/small_manifest.json"))}
os.makedirs("/home/claude/jobs/inj", exist_ok=True)
if jid in small:
    path = os.path.join("/home/claude/jobs/small", small[jid])
else:
    sys.argv = ["x", "/home/claude/jobs", "/tmp/ignore.xlsx"]
    g = {}; exec(open("/home/claude/jobs/build.py", encoding="utf-8").read().split("\nrows = []")[0], g)
    c = {}; exec(open("/home/claude/jobs/cvs.py", encoding="utf-8").read().split("\nmanifest = []")[0], c)
    from reportlab.platypus import SimpleDocTemplate, Paragraph, ListFlowable, ListItem, KeepTogether
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.units import mm
    S = dict(name_s=ParagraphStyle("n", fontName="Helvetica-Bold", fontSize=18, leading=22),
             head_s=ParagraphStyle("h", fontName="Helvetica-Bold", fontSize=11.5, leading=15, spaceBefore=2),
             cont_s=ParagraphStyle("c", fontName="Helvetica", fontSize=9.5, leading=13, spaceAfter=4),
             sec_s=ParagraphStyle("s", fontName="Helvetica-Bold", fontSize=11.5, leading=14, spaceBefore=9, spaceAfter=3),
             body_s=ParagraphStyle("b", fontName="Helvetica", fontSize=10.5, leading=14),
             role_s=ParagraphStyle("r", fontName="Helvetica", fontSize=10.5, leading=14, spaceBefore=5, spaceAfter=1))
    esc = c["esc"]
    head = g["clean_title"](j["title"])
    v, m, dm = j["v"], list(j["m"]), list(j["dm"])
    summ = g["summary"](v, m, dm).replace("2-3M", "2–3M").replace("–", "-")
    sk = g["skills_line"](v, m, dm)
    _, picks = g["bullets"](v, m, dm)
    path = f"/home/claude/jobs/inj/{rank:03d}.pdf"
    doc = SimpleDocTemplate(path, pagesize=A4, leftMargin=17*mm, rightMargin=17*mm, topMargin=14*mm, bottomMargin=12*mm,
                            title=f"Shayan Shaikh - {head}", author="Shayan Shaikh")
    st = [Paragraph("Shayan Shaikh", S["name_s"]), Paragraph(esc(head), S["head_s"]), Paragraph(c["CONTACT"], S["cont_s"]),
          Paragraph("Summary", S["sec_s"]), Paragraph(esc(summ), S["body_s"]),
          Paragraph("Skills", S["sec_s"]), Paragraph(esc(sk), S["body_s"]), Paragraph("Experience", S["sec_s"])]
    for pre, rt, meta in c["ROLES"]:
        bl = [x for x in picks if x[0] == pre]
        if not bl: continue
        items = [ListItem(Paragraph(esc(c["B"][x]), S["body_s"]), leftIndent=12, value="•") for x in bl]
        st.append(KeepTogether([Paragraph(f"<font name='Helvetica-Bold'>{esc(rt)}</font> · {meta.replace('–','-')}", S["role_s"]),
                                ListFlowable(items, bulletType="bullet", start="•", leftIndent=12, bulletFontName="Helvetica", bulletFontSize=9)]))
    st += [Paragraph("Education", S["sec_s"]),
           Paragraph("Master's in Computer Science, Muhammad Ali Jinnah University · 2018", S["body_s"]),
           Paragraph("Bachelor's in Computer Science, University of Karachi · 2016", S["body_s"])]
    doc.build(st)
co = re.sub(r"[^A-Za-z0-9]+", "-", j["co"]).strip("-")
fname = f"Shayan-Shaikh-CV-{co}.pdf"
b64 = base64.b64encode(open(path, "rb").read()).decode()
js = ("(async()=>{const b64='" + b64 + "';const bin=atob(b64);const u=new Uint8Array(bin.length);for(let i=0;i<bin.length;i++)u[i]=bin.charCodeAt(i);"
      "const file=new File([u],'" + fname + "',{type:'application/pdf'});const inputs=[...document.querySelectorAll('input[type=file]')];"
      "const target=document.querySelector('#_systemfield_resume,input[name=_systemfield_resume]')||inputs.find(el=>{let p=el;for(let k=0;k<8&&p;k++){p=p.parentElement;const l=p&&p.querySelector('label');if(l)return /resume|cv/i.test(l.innerText);}return false;})||inputs[0];"
      "if(!target)return 'no file input';const dt=new DataTransfer();dt.items.add(file);target.files=dt.files;target.dispatchEvent(new Event('input',{bubbles:true}));target.dispatchEvent(new Event('change',{bubbles:true}));"
      "await new Promise(r=>setTimeout(r,2500));return {set:target.files.length,name:target.files[0]&&target.files[0].name,inputs:inputs.length};})()")
open(f"/home/claude/jobs/inj/{rank:03d}.js", "w").write(js)
print(path, os.path.getsize(path), len(js))
