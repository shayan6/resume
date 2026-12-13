"""Compact upload copy of the master template: same content, colours and photo,
built with built-in PDF fonts (Helvetica) so the file stays ~15 KB."""
import json, sys
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer, FrameBreak, Image
from reportlab.lib.units import mm

NAVY, ORANGE, GREY, TEXT, LINE = (HexColor(c) for c in ('#002B7F', '#F97316', '#6B6E72', '#222222', '#B8BBBF'))
W, H = A4
M = 12.7 * mm
def S(name, **k):
    base = dict(fontName='Helvetica', fontSize=9.3, leading=11.6, textColor=TEXT); base.update(k)
    return ParagraphStyle(name, **base)
body = S('b'); small = S('s', fontSize=8.8, leading=11)
bul = S('bul', leftIndent=9, bulletIndent=1, spaceAfter=1.2)
head = S('h', fontSize=10, textColor=GREY, spaceBefore=6, spaceAfter=3)
role = S('r', fontName='Helvetica-Bold', fontSize=10.2, textColor=NAVY, spaceBefore=4.5, leading=12)
navyb = S('nb', fontName='Helvetica-Bold', textColor=NAVY, spaceBefore=2.5)


class Rule(Paragraph):
    pass


def H2(text, width):
    from reportlab.platypus import Table, TableStyle
    t = Table([[Paragraph(text.upper(), head)]], colWidths=[width])
    t.setStyle(TableStyle([('LINEBELOW', (0, 0), (-1, -1), 0.6, LINE), ('LEFTPADDING', (0, 0), (-1, -1), 0),
                           ('RIGHTPADDING', (0, 0), (-1, -1), 0), ('BOTTOMPADDING', (0, 0), (-1, -1), 1.5), ('TOPPADDING', (0, 0), (-1, -1), 0)]))
    return t


def build(cfg, out, photo='/home/claude/resume/photo_small.jpg'):
    LW, GAP = 113 * mm, 6 * mm
    RW = W - 2 * M - LW - GAP
    HH = 51 * mm
    top = Frame(M, H - M - HH, W - 2 * M, HH, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    left = Frame(M, M, LW, H - 2 * M - HH, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    right = Frame(M + LW + GAP, M, RW, H - 2 * M - HH, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)

    def deco(c, d):
        if not photo: return
        x, y, r = W - M - 25 * mm, H - M - 25 * mm, 12.5 * mm
        c.saveState(); p = c.beginPath(); p.circle(x + r, y + r, r); c.clipPath(p, stroke=0, fill=0)
        c.drawImage(photo, x, y, 2 * r, 2 * r); c.restoreState()
    doc = BaseDocTemplate(out, pagesize=A4, leftMargin=M, rightMargin=M, topMargin=M, bottomMargin=M,
                          title='Shayan Shaikh - Resume', author='Shayan Shaikh')
    doc.addPageTemplates([PageTemplate(frames=[top, left, right], onPage=deco)])
    sep = ' <font color="#B8BBBF">&nbsp;|&nbsp;</font> '
    f = [
        Paragraph('SHAYAN SHAIKH', S('n', fontName='Helvetica-Bold', fontSize=26, leading=30, textColor=NAVY)),
        Paragraph(cfg['headline'], S('t', fontSize=12, leading=16, textColor=ORANGE, spaceAfter=3)),
        Paragraph('Tallinn, Estonia' + sep + '+372 58975359' + sep + '<a href="mailto:shayanshaikh996@gmail.com">shayanshaikh996@gmail.com</a>', small),
        Paragraph('<a href="https://www.linkedin.com/in/shayan-shaikh/">linkedin.com/in/shayan-shaikh</a>' + sep + '<a href="https://github.com/shayan6">github.com/shayan6</a>', small),
        Paragraph('<font color="#6B6E72">Authorized to work in Estonia, no sponsorship needed &nbsp;|&nbsp; 1-month notice</font>', small),
        H2('Summary', W - 2 * M), Paragraph(cfg['summary'], body), FrameBreak(),
        H2('Experience', LW)]

    def job(t, co, when, items):
        f.append(Paragraph(t, role))
        f.append(Paragraph(f'<font color="#F97316">{co}</font>', S('c', spaceAfter=1.5, leading=11)))
        f[-1] = Paragraph(f'<font color="#F97316">{co}</font>', S('c', leading=11))
        from reportlab.platypus import Table, TableStyle
        tb = Table([[Paragraph(f'<font color="#F97316">{co}</font>', body), Paragraph(f'<font color="#6B6E72" size="8.6">{when}</font>', S('rr', alignment=2))]], colWidths=[LW * 0.6, LW * 0.4])
        tb.setStyle(TableStyle([('LEFTPADDING', (0, 0), (-1, -1), 0), ('RIGHTPADDING', (0, 0), (-1, -1), 0), ('TOPPADDING', (0, 0), (-1, -1), 0), ('BOTTOMPADDING', (0, 0), (-1, -1), 1.5)]))
        f[-1] = tb
        for x in items:
            f.append(Paragraph(x, bul, bulletText='•'))
    job('Senior Software Engineer', 'Coolbet', '08/2022 – Present &nbsp;|&nbsp; Tallinn', cfg['coolbet'])
    job('Senior Software Engineer', 'Folio3 Software', '09/2021 – 07/2022 &nbsp;|&nbsp; Karachi', [
        'Led a team of 5 engineers delivering integration and customization projects on Amazon, Salesforce, Shopify, WooCommerce and eBay.',
        'Migrated 300,000+ users and millions of transactions from on-premise to cloud by building custom migration tools.',
        'Turned client needs into build-ready functional and design specifications by running remote and on-site requirements sessions.',
        'Raised code quality across the team by running regular code and design reviews.'])
    job('Software Engineer', 'Techify Algorithm Technologies', '12/2019 – 08/2021 &nbsp;|&nbsp; Dubai', [
        'Helped the startup expand to 3 cities within a year by delivering 22+ live client projects in React, Vue.js and PHP.',
        'Achieved 99.9% uptime for client systems by maintaining their servers and virtual machines.',
        'Wrote functional and design specifications from customer requirements and supported clients after launch.',
        'Automated data- and processing-heavy tasks with optimized scripts.'])
    job('Full Stack Developer', 'TEZ Financial Services', '04/2018 – 11/2019 &nbsp;|&nbsp; Karachi', [
        'Saved the company about PKR 10M (USD 30K) by building the Tez verification portal with a fraud-analysis algorithm.',
        'Automated reconciliation of financial transactions against bank statements.',
        'Built web apps and MIS reporting portals in React, Node.js, PHP and Python, including a query portal for the marketing team and automated activity reports.'])
    f += [FrameBreak(), H2('Skills', RW)]
    for label, items in cfg['skills']:
        f.append(Paragraph(f'<font name="Helvetica-Bold" color="#002B7F">{label}</font> {items}', S('sk', spaceAfter=3)))
    f.append(H2('Key achievements', RW))
    for t, b in [('Fraud detection', 'Built an internal fraud-detection dashboard to analyze suspicious activity across multiple markets and currencies.'),
                 ('Technical communication', 'Published a software systems video on YouTube with 16K+ views.'),
                 ('Problem solving', 'Earned Gold Badges on HackerRank.')]:
        f += [Paragraph(t, navyb), Paragraph(b, body)]
    f.append(H2('Education', RW))
    f += [Paragraph("Master's in Computer Science", navyb), Paragraph('<font color="#F97316">Muhammad Ali Jinnah University &nbsp;|&nbsp; 2018</font>', body),
          Paragraph("Bachelor's in Computer Science", navyb), Paragraph('<font color="#F97316">University of Karachi &nbsp;|&nbsp; 2016</font>', body),
          Paragraph('Ranked 1st citywide in the BSc programme.', body)]
    doc.build(f)


if __name__ == '__main__':
    cfg = json.load(open(sys.argv[1])); build(cfg, sys.argv[2])
