# Job search – CVs, job matching and applying

Private workspace for Shayan Shaikh's job search. This file explains how the
whole flow works, so a new Claude chat session (or you) can pick it up without
the earlier conversation.

---

## 1. Quick start in a new Claude session

Paste something like this into a new chat:

> Clone my private repo shayan6/resume, read README.md, and continue applying
> to jobs the same way.

Claude should then:

```bash
git clone https://github.com/shayan6/resume /home/claude/repo
# the scripts use absolute paths, so link the folders where they expect them
ln -sfn /home/claude/repo/resume /home/claude/resume
ln -sfn /home/claude/repo/jobs   /home/claude/jobs
pip install reportlab openpyxl --break-system-packages   # if missing
cd /home/claude/resume && npm i docx                     # if missing
```

When the work is done, commit and push back to `main`:

```bash
cd /home/claude/repo
git -c user.name="Shayan Shaikh" -c user.email=shayanshaikh996@gmail.com commit -am "…"
git push
```

---

## 2. Standing answers for application forms

| Field | Answer |
|---|---|
| Name | Shayan Shaikh |
| Email | shayanshaikh996@gmail.com |
| Phone | +372 58975359 |
| Address | Kotka 2, Kristiine, 11315 Tallinn, Harjumaa, Estonia |
| LinkedIn | https://www.linkedin.com/in/shayan-shaikh |
| GitHub | https://github.com/shayan6 |
| Current role | Senior Software Engineer, Coolbet (since 08/2022), 7+ years total |
| Education | MSc Computer Science, Muhammad Ali Jinnah University (2018); BSc Computer Science, University of Karachi (2016) |
| Work authorization | Authorized to work in Estonia, no sponsorship needed. Other countries would need permit support. |
| Notice period | 1 month |
| Salary (employee) | €60–70K per year, or EUR 5,000–5,800 gross per month |
| Salary (contract) | USD 6–7K per month |
| Work mode | Remote or hybrid; hybrid is fine |
| AI tools used | GitHub Copilot and Claude only |
| Demographic questions | "Prefer not to answer", or leave blank if optional |

### Rules

- **Never invent experience.** Tailor wording and order only.
- Answer work-authorization questions truthfully.
- **Skip** jobs that need local right to work without a visa (for example
  Sweden-only, Ireland-only or UK on-site roles). EU on-site is OK, but not
  outside the EU.
- Leave passwords, CAPTCHAs, account creation and verification codes to
  Shayan.
- Accept the required privacy and terms boxes. Decline marketing consent and
  non-necessary cookies.
- If a form needs a long personal written answer, or anything only Shayan
  knows, don't guess. Leave the job as **To apply** and list it for him.
- Keep it short: Shayan prefers low-token, minimal-chatter work.

---

## 3. Folder map

```
resume/
  Shayan Shaikh Resume - Master Template.docx/.pdf   master CV (source of truth)
  lib.js            builds one tailored .docx from a config
  gen.js, gen_all.js, gen_new.js, build.js
                    batch generators (read jobs/top100.json etc.)
  light.py          light.build(cfg, path) -> compact ~6-15 KB PDF for uploads
  photo.png
  all/cfg/*.json    per-job CV configs (title, summary, skills order, bullets)
  all/<batch>/      generated CVs per batch: top/, week/, remote/, root/ …
  light/            compact upload PDFs (remote_NN.pdf etc.)
  out/              older full-design outputs

jobs/
  scraper.js, store_scraper.js   in-browser scrapers (LinkedIn / job boards)
  build.py, top100.py            score jobs and build top100.json / top100.xlsx
  top100.json       ranked jobs: id, title, co, loc, apply URL, match list,
                    gaps, score, rank, why
  remote_rows.json, wwr.json     remote-anywhere job batch (22 jobs)
  cv_manifest.json, top100_cvs.json, small_manifest.json
                    which CV file belongs to which job id or rank
  mkinject.py RANK  writes inj/RANK.js: a JS snippet that uploads that job's
                    compact CV into a page's <input type=file>
  mkmin.py          smaller version of the same
  inj/              generated upload snippets (e.g. inj/033.js = Bolt)
  known_apply.json  job id -> direct apply URL
  submit_log.json   log of submissions;  logsub.py RANK STATUS "notes"
  queue.py, apply-queue.xlsx, submit_queue.json   apply queue
  Shayan Shaikh - Job Matches.xlsx, top100.xlsx    match spreadsheets
```

---

## 4. The pipeline

1. **Find jobs.** Use job-board connectors (Indeed, Dice, ZipRecruiter) or the
   browser scrapers, plus Himalayas, We Work Remotely and similar remote
   boards. Target senior full-stack or backend roles (Node.js, TypeScript,
   React, SQL, Kafka/Redis, payments or fintech), in Estonia/Tallinn, remote
   EU, or remote from anywhere.
2. **Score.** `build.py` / `top100.py` compare each job's stack with the CV
   skills and give a match %, matched skills, gaps and an eligibility flag.
   The results go to `top100.json` and the spreadsheets.
3. **Tailor a CV per job.** Write a config in `resume/all/cfg/` (headline,
   summary, skills order, which Coolbet bullets lead). Run the generator to
   get `.docx` + `.pdf` in `resume/all/<batch>/`, named
   `Shayan Shaikh CV - NN Company Title.pdf`. Build a compact upload copy with
   `light.py`.
4. **Track.** Each batch also goes into a Claude Sheet with these columns:
   #, Match %, Job, Company, Remote from, Pay, Apply, Tailored CV, CV focus,
   Skills matched, Source, Notes, **Status**
   (To apply / Applied / Interview / Rejected / Skipped).
   The current remote-jobs sheet is
   https://claude.ai/artifact/7LUhaipWiM3QXEcw7KR6B5
5. **Apply** (section 5), then update Status and Notes.

---

## 5. How applying works (browser automation)

Claude uses the **built-in browser** in the Claude desktop app, where Shayan
signs in to sites himself. Claude fills forms with JavaScript on the page.

### Filling React forms

Plain `el.value = x` doesn't register in React, so use the native setter:

```js
const S=(el,v)=>{const p=Object.getOwnPropertyDescriptor(Object.getPrototypeOf(el),'value');
p.set.call(el,'');el.dispatchEvent(new Event('input',{bubbles:true}));
p.set.call(el,v);el.dispatchEvent(new Event('input',{bubbles:true}));
el.dispatchEvent(new Event('change',{bubbles:true}));el.dispatchEvent(new Event('blur',{bubbles:true}))};
```

### Uploading the CV file without a file picker

Base64 the compact PDF (`base64 -w0 resume/light/X.pdf`) and inject it:

```js
const bin=Uint8Array.from(atob(b64),c=>c.charCodeAt(0));
const dt=new DataTransfer();
dt.items.add(new File([bin],'Shayan_Shaikh_CV.pdf',{type:'application/pdf'}));
fi.files=dt.files; fi.dispatchEvent(new Event('change',{bubbles:true}));
```

`jobs/mkinject.py RANK` generates this snippet for a ranked job.

### Site notes

- **Himalayas Quick apply** (easiest): details → company questions (tick
  "I agree to terms") → Review. On Review, if "Resume" says "None added",
  click the 2nd **Edit**, upload, **Done**. Then **Send application** and look
  for "Application sent to …". The CV is now saved to the Himalayas profile.
  The phone must be +372 (type it with real keystrokes if it defaults to +1).
  "Apply now" (not Quick apply) means an external ATS.
- **Greenhouse**: the Degree dropdown uses a curly apostrophe. Type "Master"
  and click the option.
- **Ashby / Lever / Workable / Dover / Zoho**: fill fields with `S()`, inject
  the CV and submit. Shayan solves any CAPTCHA.
- **File uploads that don't take the injected file** (for example Proxify):
  ask Shayan to upload by hand.
- **Expired listings** (redirect to /jobs or "no longer available"): mark
  them Skipped.

### After each application

Update the sheet Status (and Notes), and optionally run
`python3 jobs/logsub.py RANK Applied "note"`.

---

## 6. Status snapshot (13 Dec 2026)

- **Remote batch (22 jobs):** 10 applied (Lemon.io, Proxify, Hivex Senior
  Frontend, Human Power BG, Fluence, Xperteez, B12, Eastwood & Cleef, Hivex
  NestJS, Hivex Middle Full Stack); 2 skipped; 10 still **To apply**, all
  needing external sites, accounts or written answers.
- **Earlier EU / Estonia batch:** applied to Playson, Betsson, LeoVegas, Push
  Gaming, Evolution, Sportradar, Betclic, GAMING1, evoke, Relax Gaming,
  Starship and Bolt (Senior Backend; CV = `inj/033.js` /
  `033 … Bolt Senior Backend Engineer.pdf`).
- **Bolt:** interview invitation for Senior Backend Engineer received
  11 Dec 2026.
