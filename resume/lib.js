const fs = require('fs');
const d = require('docx');
const { Document, Packer, Paragraph, TextRun, ImageRun, ExternalHyperlink, Column, ColumnBreak,
  SectionType, AlignmentType, TabStopType, BorderStyle, LevelFormat,
  HorizontalPositionRelativeFrom, VerticalPositionRelativeFrom, HorizontalPositionAlign, TextWrappingType, TextWrappingSide } = d;

const NAVY = '002B7F', ORANGE = 'F97316', GREY = '6B6E72', TEXT = '222222', LINE = 'B8BBBF';
const FONT = 'Arial';
const BODY = 19; // 9.5pt, same size as the original
const LEFT_W = 6560, GAP = 340, RIGHT_W = 3566; // A4 width 11906 - 2*720 margins = 10466

function build(cfg, outPath) {
const t = (text, o = {}) => new TextRun({ text, font: FONT, size: BODY, color: TEXT, ...o });

const heading = (text) => new Paragraph({
  spacing: { before: 150, after: 70 },
  keepNext: true,
  border: { bottom: { style: BorderStyle.SINGLE, size: 6, color: LINE, space: 2 } },
  children: [t(text.toUpperCase(), { size: 20, color: GREY, characterSpacing: 10 })],
});

const bullet = (text, brk) => new Paragraph({
  numbering: { reference: 'dots', level: 0 },
  spacing: { after: 30, line: 245 },
  children: brk ? [t(text), new ColumnBreak()] : [t(text)],
});

const role = (title, company, dates, place) => [
  new Paragraph({ spacing: { before: 110, after: 0 }, keepNext: true,
    children: [t(title, { bold: true, color: NAVY, size: 21 })] }),
  new Paragraph({ spacing: { after: 40 }, keepNext: true,
    tabStops: [{ type: TabStopType.RIGHT, position: LEFT_W }],
    children: [t(company, { color: ORANGE }), t(`\t${dates}  |  ${place}`, { color: GREY, size: 18 })] }),
];

const link = (text, url) => new ExternalHyperlink({ link: url, children: [t(text, { color: TEXT, size: 18 })] });
const sep = () => t('   |   ', { color: LINE, size: 18 });

// ---------- header (full width) ----------
const photo = new ImageRun({
  type: 'png', data: fs.readFileSync(__dirname + '/photo.png'), transformation: { width: 96, height: 96 },
  altText: { title: 'Photo', description: 'Shayan Shaikh', name: 'photo' },
  floating: {
    horizontalPosition: { relative: HorizontalPositionRelativeFrom.MARGIN, align: HorizontalPositionAlign.RIGHT },
    verticalPosition: { relative: VerticalPositionRelativeFrom.PARAGRAPH, offset: 0 },
    wrap: { type: TextWrappingType.SQUARE, side: TextWrappingSide.LEFT },
    margins: { left: 114300 },
  },
});

const header = [
  new Paragraph({ spacing: { after: 0 }, children: [photo, t('SHAYAN SHAIKH', { bold: true, size: 52, color: NAVY })] }),
  new Paragraph({ spacing: { after: 80 }, children: [t(cfg.headline, { size: 24, color: ORANGE })] }),
  new Paragraph({ spacing: { after: 30 }, children: [
    t('Tallinn, Estonia', { size: 18 }), sep(),
    t('+372 58975359', { size: 18 }), sep(),
    link('shayanshaikh996@gmail.com', 'mailto:shayanshaikh996@gmail.com'),
  ] }),
  new Paragraph({ spacing: { after: 30 }, children: [
    link('linkedin.com/in/shayan-shaikh', 'https://www.linkedin.com/in/shayan-shaikh/'), sep(),
    link('github.com/shayan6', 'https://github.com/shayan6'),
  ] }),
  new Paragraph({ spacing: { after: 60 }, children: [
    t('Authorized to work in Estonia, no sponsorship needed  |  1-month notice', { size: 18, color: GREY }),
  ] }),
  heading('Summary'),
  new Paragraph({ spacing: { after: 20, line: 250 }, children: [t(cfg.summary)] }),
];

// ---------- left column: experience ----------
const left = [
  heading('Experience'),
  ...role('Senior Software Engineer', 'Coolbet', '08/2022 – Present', 'Tallinn'),
  ...cfg.coolbet.map(x => bullet(x)),
  ...role('Senior Software Engineer', 'Folio3 Software', '09/2021 – 07/2022', 'Karachi'),
  bullet('Led a team of 5 engineers delivering integration and customization projects on Amazon, Salesforce, Shopify, WooCommerce and eBay.'),
  bullet('Migrated 300,000+ users and millions of transactions from on-premise to cloud by building custom migration tools.'),
  bullet('Turned client needs into build-ready functional and design specifications by running remote and on-site requirements sessions.'),
  bullet('Raised code quality across the team by running regular code and design reviews.'),

  ...role('Software Engineer', 'Techify Algorithm Technologies', '12/2019 – 08/2021', 'Dubai'),
  bullet('Helped the startup expand to 3 cities within a year by delivering 22+ live client projects in React, Vue.js and PHP.'),
  bullet('Achieved 99.9% uptime for client systems by maintaining their servers and virtual machines.'),
  bullet('Wrote functional and design specifications from customer requirements and supported clients after launch.'),
  bullet('Automated data- and processing-heavy tasks with optimized scripts.'),

  ...role('Full Stack Developer', 'TEZ Financial Services', '04/2018 – 11/2019', 'Karachi'),
  bullet('Saved the company about PKR 10M (USD 30K) by building the Tez verification portal with a fraud-analysis algorithm.'),
  bullet('Automated reconciliation of financial transactions against bank statements.'),
  bullet('Built web apps and MIS reporting portals in React, Node.js, PHP and Python, including a query portal for the marketing team and automated activity reports.', true),
];

// ---------- right column: skills, achievements, education ----------
const skill = (label, items) => new Paragraph({ spacing: { after: 70, line: 245 },
  children: [t(label, { bold: true, color: NAVY }), t(' '), t(items)] });

const item = (title, body, sub) => [
  new Paragraph({ spacing: { before: 60, after: 0 }, keepNext: true, children: [t(title, { bold: true, color: NAVY })] }),
  new Paragraph({ spacing: { after: 20, line: 245 }, children: [t(body, sub ? { color: ORANGE } : {})] }),
];

const right = [
  heading('Skills'),
  ...cfg.skills.map(([l, i]) => skill(l, i)),
  heading('Key achievements'),
  ...item('Fraud detection', 'Built an internal fraud-detection dashboard to analyze suspicious activity across multiple markets and currencies.'),
  ...item('Technical communication', 'Published a software systems video on YouTube with 16K+ views.'),
  ...item('Problem solving', 'Earned Gold Badges on HackerRank.'),

  heading('Education'),
  ...item("Master's in Computer Science", 'Muhammad Ali Jinnah University  |  2018', true),
  ...item("Bachelor's in Computer Science", 'University of Karachi  |  2016', true),
  new Paragraph({ spacing: { after: 0, line: 245 }, children: [t('Ranked 1st citywide in the BSc programme.')] }),
];

const page = { size: { width: 11906, height: 16838 }, margin: { top: 600, bottom: 560, left: 720, right: 720 } };

const doc = new Document({
  creator: 'Shayan Shaikh', title: 'Shayan Shaikh - Resume',
  styles: { default: { document: { run: { font: FONT, size: BODY, color: TEXT } } } },
  numbering: { config: [{ reference: 'dots', levels: [{ level: 0, format: LevelFormat.BULLET, text: '•',
    alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 220, hanging: 180 } } } }] }] },
  sections: [
    { properties: { page }, children: header },
    { properties: { page, type: SectionType.CONTINUOUS,
        column: { count: 2, space: GAP, equalWidth: false,
          children: [new Column({ width: LEFT_W, space: GAP }), new Column({ width: RIGHT_W })] } },
      children: [...left, ...right] },
  ],
});

return Packer.toBuffer(doc).then(b => fs.writeFileSync(outPath, b));
}
module.exports = build;
