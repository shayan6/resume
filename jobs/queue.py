import json, datetime as dt
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
cv = {m["id"]: m["file"] for m in json.load(open("cv_manifest.json"))}
first = [
 ("4472955260","Senior Software Engineer - Conversational AI","Glia","Estonia remote / Tallinn",90,"Waiting on you","Hours 13:00-21:00 OK? + AI-agent answers"),
 ("4429320494","Senior Software Engineer - Fincrime Reporting","Wise","Tallinn",83,"Blocked","wise.jobs would not load in the browser pane"),
 ("4403606801","Staff Platform Engineer - EU","Ashby","Remote EU",79,"Waiting on you","Approve essay + self-rating"),
 ("4488401898","Senior Software Engineer","Parloa","Berlin (on-site)",78,"Recommend skip","Needs German work authorization"),
 ("IND:aagt8xgjmq79","Senior Fullstack Engineer","Kevel","Remote EU",78,"Form not read yet",""),
 ("4495215368","Senior Software Engineer","3Y Health","Remote (Estonia), contract",77,"Waiting on you","USD monthly rate + AI-agent answers"),
 ("4460495365","Senior Full Stack Developer","Wise","Tallinn",75,"Blocked","wise.jobs would not load in the browser pane"),
 ("4485001615","Senior Software Engineer, Sudo","Glia","Remote (form asks about Poland)",74,"Waiting on you","Apply anyway or skip?"),
 ("4494624432","Senior Software Developer","Kuehne+Nagel","Tallinn",72,"Form not read yet",""),
 ("4494968193","Senior Full-Stack Engineer (Front-End Heavy)","Parim Workforce Software","Tallinn",72,"Form not read yet",""),
 ("4403610719","Senior Software Engineer, Product Engineering - EU","Ashby","Remote EU",72,"Waiting on you","Approve 2 essays"),
 ("4485526038","Senior Full Stack Engineer - EMEA","Deel","Remote EMEA",71,"Form not read yet",""),
 ("4493776454","Senior Back-End Software Engineer","Scoro","Tallinn / remote",70,"Form not read yet",""),
 ("4494019415","Staff Software Engineer, Fintech","Bolt","Tallinn hybrid",70,"Waiting on you","3 office days a week OK?"),
 ("4488953539","Senior Fullstack Engineer","PLACED","Berlin",70,"Recommend skip","Listed in Berlin; confirming"),
 ("4495839302","Senior Full Stack Engineer","5Blue Software","Remote",69,"Waiting on you","USD monthly, Python/TS/LLM years, Ukrainian"),
 ("4495218161","Founding Engineer","3Y Health","Remote (Estonia), contract",69,"Waiting on you","Same answers as 3Y Senior"),
 ("4439854823","Senior Backend Engineer","Bolt","Tallinn hybrid",68,"Waiting on you","3 office days a week OK?"),
 ("4495410032","Full Stack Engineer","Spetsy Marketing","Tallinn / remote",67,"Form not read yet","LinkedIn Easy Apply"),
 ("4454108532","Software Engineer - Frontend - Studio Team","Restream","Tallinn on-site",67,"Ready","Approve the short note"),
]
notes = {"4483461871":"Contract; needs 6-7h daily overlap with US Pacific time","4484379026":"Main stack Go; regular Istanbul visits","4494685982":"Main stack C#/.NET","4481806679":"Asks 10+ years","4471965811":"Check years required","4445744636":"Check years required","4490879971":"24-month fixed term"}
new = json.load(open("new_manifest.json"))
rows = []
for i,(jid,t,co,loc,sc,st,nx) in enumerate(first,1):
    rows.append([i,t,co,sc,loc,st,nx,cv.get(jid,""),jid])
for k,m in enumerate(sorted(new,key=lambda x:-x["score"]),21):
    nx = notes.get(m["id"],"")
    if m["score"] < 50: nx = (nx+"; " if nx else "") + "Weak fit"
    rows.append([k,m["title"],m["co"],m["score"],m["loc"] if m["loc"] not in ("Tallinn","Estonia") else m["loc"]+(" ("+m["work"].replace("On-site/unspecified","on-site / not stated")+")"),"Form not read yet",nx,m["file"],m["id"]])
wb = Workbook(); ws = wb.active; ws.title = "Apply queue"
ws["A1"] = f"Apply queue: {len(rows)} roles you're eligible for (2 per company max). Nothing is submitted without your yes."
ws["A1"].font = Font(bold=True)
hdr = ["#","Job","Company","Score","Where","Status","Next step","CV file (agent\\CVs)","Link"]
for c,h in enumerate(hdr,1): ws.cell(row=3,column=c,value=h).fill = PatternFill("solid", fgColor="F3F3F3")
for r,row in enumerate(rows,4):
    for c,v in enumerate(row[:8],1): ws.cell(row=r,column=c,value=v)
    jid=row[8]
    url = "https://to.indeed.com/"+jid[4:] if jid.startswith("IND:") else f"https://www.linkedin.com/jobs/view/{jid}"
    ws.cell(row=r,column=9,value=f'=HYPERLINK("{url}","Open")')
for col,w in zip("ABCDEFGHI",[5,46,24,7,30,18,42,52,8]): ws.column_dimensions[col].width = w
ws.freeze_panes = "C4"
wb.save("/home/claude/jobs/apply-queue.xlsx")
print(len(rows))
