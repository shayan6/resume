const fs = require('fs');
const build = require(process.env.LIB||'./lib.js');
const jobs = JSON.parse(fs.readFileSync('/home/claude/jobs/top100.json')).reduce((a, r) => (a[r.rank] = r, a), {});
const cvNames = fs.readdirSync('/mnt/user-data/outputs/CVs/Top 100').reduce((a, n) => (/^\d{3}/.test(n) && (a[+n.slice(0, 3)] = n.replace(/\.pdf$/, '')), a), {});
const OUT = '/home/claude/resume/out';
fs.mkdirSync(OUT, { recursive: true });

const focus = {
  payments: [3, 12, 54, 60], igaming: [53], backend: [41, 69], data: [51, 79],
  frontend: [23, 66, 67, 83], lead: [70, 73],
};
const focusOf = r => Object.keys(focus).find(k => focus[k].includes(r)) || 'fullstack';

const HEAD = {
  fullstack: 'Senior Full-Stack Software Engineer',
  payments: 'Senior Software Engineer, Payments & Wallets',
  igaming: 'Senior Full-Stack Engineer, iGaming & Payments',
  backend: 'Senior Backend Software Engineer',
  data: 'Senior Backend Engineer, Data & Event Streaming',
  frontend: 'Senior Full-Stack Engineer, React & TypeScript',
  lead: 'Senior Full-Stack Engineer & Team Lead',
};
const S1 = {
  fullstack: 'Senior full-stack engineer with 7+ years building React, TypeScript and Node.js products, most recently the wallet and payment systems behind a platform with millions of users at Coolbet.',
  payments: 'Senior software engineer with 7+ years in fintech and payments, most recently building the wallet, payout and reconciliation services that handle millions of transactions at Coolbet.',
  igaming: 'Senior full-stack engineer with 7+ years, the last four building iGaming wallet, bonus, wagering and payment systems for a platform with millions of users at Coolbet.',
  backend: 'Senior backend engineer with 7+ years building Node.js and TypeScript services, most recently the wallet, payment and reconciliation systems behind a platform with millions of users at Coolbet.',
  data: 'Senior backend engineer with 7+ years building data-heavy systems, most recently Kafka consumers, SQL reconciliation and Elasticsearch-backed services for a platform with millions of users at Coolbet.',
  frontend: 'Senior full-stack engineer with 7+ years of React and TypeScript, building dashboards and web apps backed by Node.js services, most recently for a platform with millions of users at Coolbet.',
  lead: 'Senior full-stack engineer with 7+ years building React, TypeScript and Node.js products, including leading a team of 5 engineers and writing the specifications behind client projects.',
};
const S2 = 'Experienced in large cloud migrations (2–3M users), real-time transaction processing with Kafka, Redis and Elasticsearch, integrating 200+ third-party providers, and leading a team of 5.';
const S2_LEAD = 'Experienced in large cloud migrations (2–3M users), wallet and payment systems handling millions of transactions daily, and real-time processing with Kafka, Redis and Elasticsearch.';

const B = {
  wallet: 'Implemented a wallet architecture that separates bonus and real-money balances, supporting millions of financial transactions daily, by reworking balance handling and transaction workflows.',
  providers: 'Integrated 200+ providers across 15+ markets by building services, scheduled tasks and Kafka consumers for wallets, bonuses, wagering, autopayout, reconciliation and payments.',
  realtime: 'Kept transaction processing real-time and reliable at high volume by building on Redis, Kafka and Elasticsearch.',
  migration: 'Helped migrate 2–3 million users and their full transaction history from on-premise to cloud with data integrity preserved and minimal disruption.',
  dash: 'Delivered internal dashboards and scalable backend services for millions of platform users with React, TypeScript, Redux, Node.js and SQL.',
};
const ORDER = {
  fullstack: ['dash', 'wallet', 'providers', 'realtime', 'migration'],
  frontend: ['dash', 'wallet', 'providers', 'realtime', 'migration'],
  payments: ['wallet', 'providers', 'realtime', 'migration', 'dash'],
  igaming: ['wallet', 'providers', 'realtime', 'migration', 'dash'],
  backend: ['providers', 'realtime', 'wallet', 'migration', 'dash'],
  data: ['realtime', 'migration', 'providers', 'wallet', 'dash'],
  lead: ['dash', 'wallet', 'migration', 'providers', 'realtime'],
};

const CATS = {
  'Frontend:': ['React', 'TypeScript', 'JavaScript', 'Redux', 'Next.js', 'Vue.js', 'HTML5', 'CSS3/SASS', 'Material-UI', 'Ant Design'],
  'Backend:': ['Node.js', 'PHP (Laravel)', 'Python', 'REST', 'GraphQL', 'Socket.IO', 'JWT', 'OAuth', 'Keycloak'],
  'Data & messaging:': ['PostgreSQL', 'MySQL', 'SQL Server', 'MongoDB', 'Redis', 'Kafka', 'Elasticsearch'],
  'Cloud & DevOps:': ['AWS', 'Docker', 'Kubernetes', 'CI/CD', 'Jenkins', 'Git', 'Linux'],
  'Ways of working:': ['Agile/Scrum', 'code and design reviews', 'requirements and specifications', 'team leadership'],
};
const ALIAS = { 'REST APIs': 'REST', 'SQL': 'PostgreSQL', 'Vue.js': 'Vue.js' };
const BACKEND_FIRST = ['backend', 'data', 'payments'];

function skillsFrom(mm, f) {
  const m = mm.map(k => ALIAS[k] || k);
  const cats = JSON.parse(JSON.stringify(CATS));
  if (m.includes('Microservices')) cats['Backend:'].splice(2, 0, 'Microservices');
  if (m.includes('Event-driven')) cats['Backend:'].splice(2, 0, 'Event-driven (Kafka)');
  let keys = Object.keys(cats);
  if (BACKEND_FIRST.includes(f)) keys = ['Backend:', 'Data & messaging:', 'Frontend:', 'Cloud & DevOps:', 'Ways of working:'];
  if (f === 'lead') { cats['Ways of working:'] = ['team leadership', 'code and design reviews', 'requirements and specifications', 'Agile/Scrum']; }
  return keys.map(k => {
    const hit = cats[k].filter(s => m.some(x => s === x || s.startsWith(x + ' ') || s.startsWith('Event-driven') && x === 'Event-driven'));
    return [k, [...hit, ...cats[k].filter(s => !hit.includes(s))].join(', ')];
  });
}


const MANUAL = {3:'payments',12:'payments',54:'payments',60:'payments',53:'igaming',41:'backend',69:'backend',51:'data',79:'data',23:'frontend',66:'frontend',67:'frontend',83:'frontend',70:'lead',73:'lead'};
function focusFor(j) {
  if (j.rank && MANUAL[j.rank]) return MANUAL[j.rank];
  const t = (j.title + ' ' + j.co).toLowerCase();
  if (/payment|ledger|fincrime|fintech|wallet/.test(t)) return 'payments';
  if (/gaming|playson|relax|casino|igaming/.test(t)) return 'igaming';
  if (/data platform/.test(t)) return 'data';
  if (/back-?end/.test(t)) return 'backend';
  if (/front-?end/.test(t)) return 'frontend';
  if (/\blead\b|staff|architect|founding|principal/.test(t)) return 'lead';
  return 'fullstack';
}
const all = JSON.parse(fs.readFileSync('/home/claude/resume/alljobs.json'));
(async () => {
  for (const j of all) {
    const f = focusFor(j);
    jobs[j.rank || -1] = jobs[j.rank] || { m: j.m };
    const sk = skillsFrom(j.m || [], f);
    const cfg = { headline: HEAD[f], summary: S1[f] + ' ' + (f === 'lead' ? S2_LEAD : S2), coolbet: ORDER[f].map(k => B[k]), skills: sk };
    const dir = `/home/claude/resume/all/${j.dir}`; fs.mkdirSync(dir, { recursive: true });
    fs.mkdirSync('/home/claude/resume/all/cfg', { recursive: true }); fs.writeFileSync(`/home/claude/resume/all/cfg/${j.name}.json`, JSON.stringify(cfg));
    await build(cfg, `${dir}/${j.name}.docx`);
    j.focus = f;
  }
  fs.writeFileSync('/home/claude/resume/all/focus.json', JSON.stringify(all.map(j => [j.dir, j.name, j.focus])));
  console.log(all.length, 'built');
})();
