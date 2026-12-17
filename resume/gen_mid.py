import json, re, sys, copy
sys.path.insert(0,'/home/claude/resume'); sys.path.insert(0,'/home/claude/jobs')
import light
from mid import rows
C='all/cfg/Shayan Shaikh CV - '
base={'fullstack':json.load(open(C+'21 Hivex Middle Full Stack Developer.json')),
      'frontend':json.load(open(C+'04 Hivex Senior Frontend Developer.json')),
      'backend':json.load(open(C+'12 Hivex Backend Developer NestJS.json'))}
HEAD={'fullstack':'Full-Stack Software Engineer (React, TypeScript, Node.js)','frontend':'Frontend-Focused Full-Stack Engineer (React, TypeScript)',
 'backend':'Backend Software Engineer (Node.js, TypeScript)','php':'Full-Stack Engineer (PHP/Laravel, JavaScript, React)',
 'payments':'Full-Stack Engineer, Payments & Fintech (TypeScript, Node.js)','ai':'Full-Stack Product Engineer (TypeScript, React, Node.js)'}
SUM={'php':'Full-stack engineer with 7+ years building web products with PHP (Laravel), JavaScript/TypeScript, React and Node.js, most recently the wallet and payment systems behind a platform with millions of users at Coolbet.',
 'payments':'Full-stack engineer with 7+ years in fintech and payments, most recently building the wallet, payout and reconciliation services that handle millions of transactions at Coolbet with TypeScript, Node.js, React and SQL.',
 'ai':'Full-stack engineer with 7+ years shipping React, TypeScript and Node.js products end to end, most recently the wallet and payment systems behind a platform with millions of users at Coolbet; uses AI coding tools (GitHub Copilot, Claude) daily.'}
TAIL=' Experienced in large cloud migrations (2–3M users), real-time transaction processing with Kafka, Redis and Elasticsearch, integrating 200+ third-party providers, and leading a team of 5.'
def focus(r):
    t=r['title'].lower();m=r['m']
    if re.search(r'php|laravel|symfony|drupal',t) or (m.startswith('PHP') or ',PHP' in m and 'React' not in m): return 'php'
    if re.search(r'front|react|ui|design engineer',t): return 'frontend'
    if re.search(r'\bai\b|agentic|llm',t): return 'ai'
    if re.search(r'payment|fintech|ig',r['dm']) and 'front' not in t: return 'payments'
    if re.search(r'back|node|platform|cloud|integration|sdk|p2p|systems|aws',t): return 'backend'
    return 'fullstack'
def reorder(line,m):
    items=[x.strip() for x in line.split(',')];ml=[x.lower().replace('.js','').replace(' (laravel)','') for x in m.split(',') if x]
    hit=lambda s:any(k in s.lower().replace('.js','') for k in ml)
    return ', '.join([x for x in items if hit(x)]+[x for x in items if not hit(x)])
man=[]
for i,r in enumerate(rows,1):
    f=focus(r);c=copy.deepcopy(base['frontend' if f=='frontend' else 'backend' if f in('backend','payments') else 'fullstack'])
    c['headline']=HEAD[f]
    if f in SUM: c['summary']=SUM[f]+TAIL
    else: c['summary']=re.sub(r'^Senior ','',c['summary']).capitalize() if c['summary'].startswith('Senior') else c['summary']
    c['summary']=c['summary'][0].upper()+c['summary'][1:]
    sk=c['skills']
    if f=='php': sk=[sk[1],sk[0]]+sk[2:]
    c['skills']=[[k,reorder(v,r['m'])] if k!='Ways of working:' else [k,v] for k,v in sk]
    name=re.sub(r'[^A-Za-z0-9 .\-]','',f"Shayan Shaikh CV - M{i:02d} {r['co']} {r['title']}")[:90].strip()
    light.build(c,f'all/mid/{name}.pdf'); json.dump(c,open(f'all/cfg/{name}.json','w'))
    man.append(dict(n=i,file=name+'.pdf',focus=f))
json.dump(man,open('/home/claude/jobs/mid_cvs.json','w'),indent=0)
print(len(man),{k:sum(1 for x in man if x['focus']==k) for k in HEAD})
