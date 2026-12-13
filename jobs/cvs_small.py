import json, os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, ListFlowable, ListItem, KeepTogether
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

FD = "/usr/share/fonts/truetype/liberation/"
pdfmetrics.registerFont(TTFont("LS", FD + "LiberationSans-Regular.ttf"))
pdfmetrics.registerFont(TTFont("LSB", FD + "LiberationSans-Bold.ttf"))
from reportlab.pdfbase.pdfmetrics import registerFontFamily
registerFontFamily("LS", normal="LS", bold="LSB", italic="LS", boldItalic="LSB")

OUT = "/home/claude/jobs/small"
os.makedirs(OUT, exist_ok=True)

B = {
    "C1": "Enabled bonus and real-money balances to be tracked and wagered independently for millions of players across 15+ markets by implementing a separated-balance wallet architecture in Node.js, TypeScript and SQL.",
    "C2": "Scaled the platform to 200+ providers across 15+ markets by building the services, scheduled tasks and Kafka consumers behind wallets, bonuses, wagering tools, autopayout, reconciliation and payments.",
    "C3": "Delivered reliable, real-time processing for millions of financial transactions by building Kafka consumers, Redis caching and Elasticsearch indexing for wallet and payment events.",
    "C4": "Automated player payouts and transaction reconciliation for a platform serving millions of users by building autopayout and reconciliation services that match platform transactions to provider records.",
    "C5": "Moved 2–3M user accounts and their full transaction history from on-premise to cloud, preserving data integrity with minimal disruption, as part of the platform migration team.",
    "C6": "Gave risk teams one view of suspicious activity across multiple markets and currencies by designing and building an internal fraud-detection dashboard.",
    "C7": "Gave internal teams self-serve tools for a platform with millions of users by building React, TypeScript and Redux dashboards on Node.js and SQL APIs.",
    "F1": "Delivered integration and customization projects on Amazon, Salesforce, Shopify, WooCommerce and eBay by leading a 5-engineer team through code and design reviews and client requirements sessions.",
    "F2": "Migrated 300,000+ users and millions of transactions from on-premise to cloud by building custom migration tools.",
    "F3": "Turned remote and on-site client sessions into functional and design specifications that guided each implementation.",
    "T1": "Helped an early-stage startup expand to 3 cities within a year, shipping 22+ projects to production, by building and deploying web applications in React.js, Vue.js and PHP.",
    "T2": "Maintained 99.9% uptime for client systems, beating client expectations, by administering and tuning servers and virtual machines.",
    "Z1": "Saved approximately PKR 10M in fraud losses by building the Tez verification portal with a fraud-analysis algorithm.",
    "Z2": "Removed manual reconciliation work for the finance team by automating the matching of financial transactions against bank statements.",
    "Z3": "Gave the marketing team self-serve data access by building a custom query portal and automated reports with React.js, Node.js and PHP.",
}
ROLES = [
    ("C", "Senior Software Engineer, Coolbet", "Tallinn, Estonia · Aug 2022 – Present"),
    ("F", "Senior Software Engineer, Folio3 Software", "Karachi, Pakistan · Sep 2021 – Jul 2022"),
    ("T", "Software Engineer, Techify Algorithm Technologies", "Dubai, UAE · Dec 2019 – Aug 2021"),
    ("Z", "Full Stack Developer, TEZ Financial Services", "Karachi, Pakistan · Apr 2018 – Nov 2019"),
]
FS_MIG = "I've also worked on two on-premise-to-cloud migrations, of 2–3M and 300K+ users."
FRAUD = "I've also built fraud tooling, from a verification portal that saved about PKR 10M to an internal fraud-detection dashboard."
PAYW = "My payments work covers wallets, payouts and reconciliation across 200+ providers."
PHPV = "I've also shipped PHP and Vue.js products, including 22+ live projects at a growing startup."

J = [
 dict(n=1, id="4472955260", file="Glia Conversational AI", head="Senior Software Engineer - Conversational AI",
      sum="Senior full-stack engineer with 7+ years of TypeScript, Node.js and React, building products for high-traffic iGaming and fintech platforms. At Coolbet I build wallet, payment and bonus services on Kafka, PostgreSQL and AWS, used by millions of players across 15+ markets. " + FRAUD,
      sk="TypeScript, Node.js, React, JavaScript, SQL, PostgreSQL, Kafka, Redis, Elasticsearch, Docker, Kubernetes, AWS, REST APIs, CI/CD",
      b="C1 C2 C3 C7 C5 F1 F2 T1 Z1"),
 dict(n=2, id="4429320494", file="Wise Fincrime Reporting", head="Senior Software Engineer - Fincrime Reporting",
      sum="Senior software engineer with 7+ years building payment and wallet systems in TypeScript, Kafka and SQL for regulated iGaming and fintech. At Coolbet I build wallet, bonus, wagering, autopayout and reconciliation services across 200+ providers in 15+ markets. " + FRAUD,
      sk="TypeScript, Node.js, React, Next.js, SQL, PostgreSQL, Kafka, Redis, Elasticsearch, Docker, Kubernetes, AWS, REST APIs, CI/CD, payment provider integrations, reconciliation",
      b="C1 C2 C3 C4 C6 F2 F1 T1 Z1 Z2"),
 dict(n=3, id="4403606801", file="Ashby Staff Platform", head="Staff Platform Engineer",
      sum="Senior software engineer with 7+ years in TypeScript, Node.js and React, including leading a 5-engineer delivery team. At Coolbet I build payment and wallet services on PostgreSQL, Redis and Kafka for millions of users across 15+ markets. At Folio3 I ran code and design reviews and turned client requirements into technical specifications.",
      sk="TypeScript, Node.js, React, SQL, PostgreSQL, Redis, Kafka, Elasticsearch, GraphQL, REST APIs, event-driven architecture, Docker, Kubernetes, AWS, CI/CD",
      b="C1 C2 C3 C5 F1 F3 F2 T2 T1 Z1"),
 dict(n=4, id="4488401898", file="Parloa", head="Senior Software Engineer",
      sum="Senior full-stack engineer with 7+ years of TypeScript, Node.js and React, building products for high-traffic iGaming and fintech platforms. At Coolbet I build event-driven wallet, payment and bonus services on Kafka, Kubernetes and AWS, used by millions of players across 15+ markets. " + FS_MIG,
      sk="TypeScript, Node.js, React, Kafka, microservices, event-driven architecture, SQL, PostgreSQL, MongoDB, Redis, Elasticsearch, Docker, Kubernetes, AWS",
      b="C1 C2 C3 C7 C5 F1 F2 T1 Z1"),
 dict(n=5, id="IND:aagt8xgjmq79", file="Kevel", head="Senior Fullstack Engineer",
      sum="Senior full-stack engineer with 7+ years of TypeScript, Node.js and React, building distributed, real-time services for high-traffic iGaming and fintech platforms. At Coolbet I build wallet, payment and bonus services on transactional data models for millions of players across 15+ markets. I've modernized legacy systems through two on-premise-to-cloud migrations, of 2–3M and 300K+ users.",
      sk="TypeScript, Node.js, React, SQL, PostgreSQL, Redis, Kafka, Elasticsearch, REST APIs, Docker, Kubernetes, AWS, CI/CD, Git",
      b="C1 C3 C2 C5 C7 F1 F2 T2 T1 Z1"),
 dict(n=6, id="4495215368", file="3Y Health Senior Software Engineer", head="Senior Software Engineer",
      sum="Senior full-stack engineer with 7+ years of TypeScript, Node.js and React, building products for high-traffic iGaming and fintech platforms. At Coolbet I build wallet, payment and bonus services on PostgreSQL and AWS, used by millions of players across 15+ markets. " + PAYW,
      sk="TypeScript, Node.js, React, Next.js, GraphQL, REST APIs, SQL, PostgreSQL, Redis, Kafka, Elasticsearch, Docker, Kubernetes, AWS",
      b="C1 C2 C7 C5 F1 F2 T1 Z1 Z3"),
 dict(n=7, id="4460495365", file="Wise Full Stack", head="Senior Full Stack Developer",
      sum="Senior full-stack engineer with 7+ years building payment and wallet products in TypeScript, React and Node.js for regulated iGaming and fintech. At Coolbet I build wallet, bonus, autopayout and reconciliation services across 200+ providers in 15+ markets, plus the React dashboards that teams use to run them. " + FRAUD,
      sk="TypeScript, JavaScript, React, Node.js, SQL, PostgreSQL, Redis, Kafka, Docker, Kubernetes, AWS, REST APIs, CI/CD, payment provider integrations, reconciliation",
      b="C1 C2 C7 C4 C6 F1 F2 T1 Z1 Z2"),
 dict(n=8, id="4485001615", file="Glia Sudo", head="Senior Software Engineer, Sudo",
      sum="Senior full-stack engineer with 7+ years of Node.js, React and Kafka, building event-driven products for high-traffic iGaming and fintech platforms. At Coolbet I build wallet, payment and bonus services on PostgreSQL and AWS, used by millions of players across 15+ markets. I've worked on regulated money flows at both an iGaming operator and a fintech company.",
      sk="Node.js, TypeScript, JavaScript, React, Kafka, event-driven architecture, SQL, PostgreSQL, Redis, Elasticsearch, Docker, Kubernetes, AWS, CI/CD",
      b="C2 C3 C1 C5 C7 F1 F2 T1 Z1"),
 dict(n=9, id="4494624432", file="Kuehne Nagel", head="Senior Software Developer",
      sum="Senior full-stack engineer with 7+ years of TypeScript, React and Kafka, building microservice-based products for high-traffic iGaming and fintech platforms. At Coolbet I build wallet, payment and bonus services used by millions of players across 15+ markets. " + FS_MIG,
      sk="TypeScript, JavaScript, React, Node.js, microservices, REST APIs, Kafka, SQL, PostgreSQL, Redis, Elasticsearch, Docker, AWS, CI/CD",
      b="C1 C2 C3 C7 C5 F1 F2 T1 Z1"),
 dict(n=10, id="4494968193", file="Parim", head="Senior Full-Stack Engineer (Front-End Heavy)",
      sum="Senior full-stack engineer with 7+ years in React, TypeScript and Next.js, building dashboards and web apps for high-traffic iGaming and fintech platforms. At Coolbet I build internal React and TypeScript dashboards, and the Node.js services behind them, for a platform with millions of users. I also bring Vue.js and GraphQL experience and work end to end, from API to UI.",
      sk="React, TypeScript, JavaScript, Next.js, Redux, Vue.js, HTML5, CSS3, GraphQL, REST APIs, Node.js, SQL, Redis, CI/CD",
      b="C7 C1 C2 C3 C5 F1 F2 T1 Z3 Z1"),
 dict(n=11, id="4403610719", file="Ashby Product Engineering", head="Senior Software Engineer, Product Engineering",
      sum="Senior full-stack engineer with 7+ years of TypeScript, Node.js and React, building products for high-traffic iGaming and fintech platforms. At Coolbet I build wallet, payment and bonus services on PostgreSQL and Redis, used by millions of players across 15+ markets, plus the React dashboards that teams use to run them. " + FS_MIG,
      sk="TypeScript, Node.js, React, GraphQL, REST APIs, SQL, PostgreSQL, Redis, Kafka, Elasticsearch, Docker, Kubernetes, AWS, CI/CD",
      b="C1 C2 C7 C3 C5 F1 F2 T1 Z1"),
 dict(n=12, id="4485526038", file="Deel", head="Senior Full Stack Engineer",
      sum="Senior full-stack engineer with 7+ years of TypeScript, Node.js and React, building microservice-based products for high-traffic iGaming and fintech platforms. At Coolbet I build wallet, payment and bonus services on PostgreSQL, Docker and Kubernetes, used by millions of players across 15+ markets. " + PAYW,
      sk="TypeScript, Node.js, React, Next.js, JavaScript, microservices, REST APIs, SQL, PostgreSQL, Redis, Kafka, Docker, Kubernetes, AWS",
      b="C1 C2 C4 C7 C5 F1 F2 T1 Z1"),
 dict(n=13, id="4493776454", file="Scoro", head="Senior Back-End Software Engineer",
      sum="Senior backend engineer with 7+ years in TypeScript, SQL and PHP, building high-throughput services for iGaming and fintech platforms. At Coolbet I build Redis-backed services and Elasticsearch pipelines for real-time wallet and payment processing across 200+ provider integrations. " + PHPV,
      sk="TypeScript, Node.js, PHP, Laravel, SQL, MySQL, PostgreSQL, Redis, Elasticsearch, GraphQL, REST APIs, Vue.js, React, CI/CD",
      b="C3 C2 C1 C4 C5 F2 F1 T1 T2 Z2 Z3"),
 dict(n=14, id="4494019415", file="Bolt Fintech", head="Staff Software Engineer, Fintech",
      sum="Senior software engineer with 7+ years building payment and wallet systems in Node.js, TypeScript and React for regulated iGaming and fintech, including leading a 5-engineer team. At Coolbet I build wallet, bonus, wagering, autopayout and reconciliation services across 200+ providers in 15+ markets, including the separation of bonus and real-money balances. " + FRAUD,
      sk="Node.js, TypeScript, React, SQL, PostgreSQL, Kafka, Redis, microservices, Docker, Kubernetes, AWS, REST APIs, payment provider integrations, wallets, reconciliation",
      b="C1 C2 C4 C3 C6 F1 F2 T1 Z1 Z2"),
 dict(n=15, id="4488953539", file="PLACED", head="Senior Fullstack Engineer",
      sum="Senior full-stack engineer with 7+ years of TypeScript, Node.js and React, building products for high-traffic iGaming and fintech platforms. At Coolbet I build wallet, payment and bonus services on PostgreSQL, Redis and AWS, used by millions of players across 15+ markets. " + FS_MIG,
      sk="TypeScript, Node.js, React, Next.js, SQL, PostgreSQL, Redis, REST APIs, Docker, AWS, CI/CD, Kafka, Elasticsearch, Kubernetes",
      b="C1 C2 C7 C5 C3 F1 F2 T1 Z1"),
 dict(n=16, id="4495839302", file="5Blue", head="Senior Full Stack Engineer",
      sum="Senior full-stack engineer with 7+ years of TypeScript, Node.js and React, building products for high-traffic iGaming and fintech platforms. At Coolbet I build wallet, payment and bonus services used by millions of players across 15+ markets. " + PAYW,
      sk="TypeScript, Node.js, React, MongoDB, REST APIs, Docker, SQL, PostgreSQL, Redis, Kafka, Elasticsearch, Kubernetes, AWS, CI/CD",
      b="C1 C2 C7 C4 C5 F1 F2 T1 Z1"),
 dict(n=17, id="4495218161", file="3Y Health Founding Engineer", head="Founding Engineer",
      sum="Senior full-stack engineer with 7+ years of TypeScript, Node.js and React, who has built from zero at a startup and run systems at scale in production. I helped an early-stage startup ship 22+ live projects and expand to 3 cities in a year, and at Coolbet I build wallet and payment services used by millions of players across 15+ markets. I've also led a 5-engineer team and run client requirements sessions.",
      sk="TypeScript, Node.js, React, Next.js, GraphQL, REST APIs, SQL, PostgreSQL, Redis, Kafka, Docker, Kubernetes, AWS, CI/CD",
      b="C1 C2 C7 C5 F1 F3 F2 T1 T2 Z1 Z3"),
 dict(n=18, id="4439854823", file="Bolt Backend", head="Senior Backend Engineer",
      sum="Senior backend engineer with 7+ years in Node.js, TypeScript and SQL, focused on event-driven transaction systems. At Coolbet I build Kafka consumers, Redis-backed services and Elasticsearch pipelines for real-time wallet and payment processing across 200+ provider integrations. " + FS_MIG,
      sk="Node.js, TypeScript, SQL, PostgreSQL, microservices, Kafka, Redis, Elasticsearch, REST APIs, Docker, Kubernetes, AWS, CI/CD, Git",
      b="C2 C3 C1 C4 C5 F2 F1 T2 Z2"),
 dict(n=19, id="4495410032", file="Spetsy", head="Full Stack Engineer",
      sum="Senior full-stack engineer with 7+ years of TypeScript, Node.js and React, building products for high-traffic iGaming and fintech platforms. At Coolbet I build wallet, payment and bonus services on PostgreSQL, Docker and Kubernetes, used by millions of players across 15+ markets. " + PHPV,
      sk="TypeScript, Node.js, React, Next.js, JavaScript, PHP, SQL, PostgreSQL, REST APIs, Docker, Kubernetes, Redis, Kafka, CI/CD",
      b="C1 C2 C7 C5 F1 F2 T1 Z3 Z1"),
 dict(n=20, id="4454108532", file="Restream", head="Software Engineer - Frontend",
      sum="Senior frontend-focused engineer with 7+ years in React, TypeScript and Node.js, shipping dashboards and web apps end to end. At Coolbet I build internal React and TypeScript dashboards, and the services behind them, for a platform with millions of users. I work across the stack too, from SQL and Docker to Kubernetes and AWS.",
      sk="React, TypeScript, JavaScript, Redux, Next.js, HTML5, CSS3, Node.js, REST APIs, SQL, Docker, Kubernetes, AWS, CI/CD",
      b="C7 C1 C2 C5 F1 F2 T1 Z3 Z1"),
]

name_s = ParagraphStyle("n", fontName="Helvetica-Bold", fontSize=18, leading=22)
head_s = ParagraphStyle("h", fontName="Helvetica-Bold", fontSize=11.5, leading=15, spaceBefore=2)
cont_s = ParagraphStyle("c", fontName="Helvetica", fontSize=9.5, leading=13, spaceAfter=4)
sec_s = ParagraphStyle("s", fontName="Helvetica-Bold", fontSize=11.5, leading=14, spaceBefore=9, spaceAfter=3)
body_s = ParagraphStyle("b", fontName="Helvetica", fontSize=10.5, leading=14)
role_s = ParagraphStyle("r", fontName="Helvetica", fontSize=10.5, leading=14, spaceBefore=5, spaceAfter=1)
CONTACT = "Tallinn, Estonia · +372 58975359 · shayanshaikh996@gmail.com · linkedin.com/in/shayan-shaikh · github.com/shayan6"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


manifest = []
for j in J:
    fn = f"Shayan Shaikh CV - {j['file']}.pdf"
    path = os.path.join(OUT, fn)
    doc = SimpleDocTemplate(path, pagesize=A4, leftMargin=17*mm, rightMargin=17*mm, topMargin=14*mm, bottomMargin=12*mm,
                            title=f"Shayan Shaikh - {j['head']}", author="Shayan Shaikh")
    st = [Paragraph("Shayan Shaikh", name_s), Paragraph(esc(j["head"]), head_s), Paragraph(CONTACT, cont_s),
          Paragraph("Summary", sec_s), Paragraph(esc(j["sum"]), body_s),
          Paragraph("Skills", sec_s), Paragraph(esc(j["sk"]), body_s),
          Paragraph("Experience", sec_s)]
    ids = j["b"].split()
    for pre, title, meta in ROLES:
        bl = [x for x in ids if x[0] == pre]
        if not bl:
            continue
        items = [ListItem(Paragraph(esc(B[x]), body_s), leftIndent=12, value="•") for x in bl]
        st.append(KeepTogether([Paragraph(f"<font name='Helvetica-Bold'>{esc(title)}</font> · {meta}", role_s),
                                ListFlowable(items, bulletType="bullet", start="•", leftIndent=12, bulletFontName="Helvetica", bulletFontSize=9)]))
    st += [Paragraph("Education", sec_s),
           Paragraph("Master's in Computer Science, Muhammad Ali Jinnah University · 2018", body_s),
           Paragraph("Bachelor's in Computer Science, University of Karachi · 2016", body_s)]
    doc.build(st)
    from pypdf import PdfReader
    pages = len(PdfReader(path).pages)
    manifest.append(dict(n=j["n"], id=j["id"], file=fn, head=j["head"], pages=pages))
json.dump(manifest, open("/home/claude/jobs/small_manifest.json", "w"), indent=1)
for m in manifest:
    print(m["n"], m["pages"], m["file"])
