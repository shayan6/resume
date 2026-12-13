import json
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
t = json.load(open("top100.json"))
cvs = {r["rank"]: r["file"] for r in json.load(open("top100_cvs.json"))}
wb = Workbook(); ws = wb.active; ws.title = "Top 100 worldwide"
ws["A1"] = "Top 100 matches worldwide, posted 3 Nov - 3 Dec 2026, sorted by match %. Match % = stack/domain/seniority fit plus whether you can take the job from Estonia."
ws["A1"].font = Font(bold=True)
hdr = ["Rank", "Match %", "Job title", "Company", "Location", "Work mode", "Eligible from Estonia?", "Posted", "Salary",
       "Apply", "Why it matches", "Gaps to prepare", "Tailored CV (agent\\CVs\\Top 100)", "Listing"]
for c, h in enumerate(hdr, 1):
    cell = ws.cell(row=3, column=c, value=h); cell.font = Font(bold=True); cell.fill = PatternFill("solid", fgColor="F3F3F3")
for r, j in enumerate(t, 4):
    gaps = ", ".join(j["gaps"])
    fl = j["flags"] if j["flags"] and len(j["flags"]) < 40 else ""
    if fl and fl not in gaps:
        gaps = (gaps + "; " if gaps else "") + fl
    wm = j["wm"].replace("On-site / not stated", "Not stated")
    row = [j["rank"], j["score"], j["title"], j["co"], j["loc"], wm, j["el"], j["date"], j["sal"] or "Not listed"]
    for c, v in enumerate(row, 1):
        ws.cell(row=r, column=c, value=v)
    ws.cell(row=r, column=10, value=f'=HYPERLINK("{j["apply"]}","Apply")')
    ws.cell(row=r, column=11, value=j["why"])
    ws.cell(row=r, column=12, value=gaps or "None flagged")
    ws.cell(row=r, column=13, value=cvs[j["rank"]])
    ws.cell(row=r, column=14, value=f'=HYPERLINK("{j["li"]}","{j["src"]}")')
for col, w in zip("ABCDEFGHIJKLMN", [6, 8, 44, 24, 30, 11, 30, 11, 18, 8, 70, 34, 60, 9]):
    ws.column_dimensions[col].width = w
ws.freeze_panes = "D4"
wb.save("top100.xlsx")
print(ws.max_row)
