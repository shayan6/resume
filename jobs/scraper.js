async (maxPages, tag) => {
  const f = eval('(' + JSON.parse(localStorage.getItem('__cl_fns')).analyze + ')');
  const W = JSON.parse(localStorage.getItem('__cl_w') || '{}');
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  window.__scrStatus = {tag, done: false, n: 0, pages: 0, err: null};
  const today = new Date('2026-12-03');
  const toDate = h => { const m = h.match(/(\d+)\s+(minute|hour|day|week|month)s?\s+ago/); if (!m) return ''; const n = +m[1]; const mult = {minute: 0, hour: 0, day: 1, week: 7, month: 30}[m[2]]; const d = new Date(today - n * mult * 864e5); return d.toISOString().slice(0, 10); };
  try {
    for (let pg = 0; pg < maxPages; pg++) {
      const main = document.querySelector('main');
      let cards = [...main.querySelectorAll('div[role=button]')].filter(e => /ago|Viewed|Easy Apply|Applied|Saved|\(Remote\)|\(Hybrid\)|\(On-site\)/.test(e.innerText || '') && (e.innerText || '').length < 700);
      cards = cards.filter(e => !cards.some(o => o !== e && o.contains(e)));
      for (const c of cards) {
        const lines = c.innerText.split('\n').map(s => s.trim()).filter(Boolean);
        const title = (lines.find(l => !/Verified job/.test(l)) || lines[0]).replace(/\s*\(Verified job\)/, '');
        const ti = lines.findIndex(l => l === title);
        const co = lines[ti + 1] || '';
        const loc = lines.find((l, i) => i > ti + 1 && /\((Remote|Hybrid|On-site)\)|,|United States|Kingdom|Germany|Estonia|European Union|Remote/.test(l)) || '';
        const before = location.href;
        c.click();
        let id = null;
        for (let k = 0; k < 20; k++) { await sleep(250); const m = location.href.match(/currentJobId=(\d+)/); if (m && (location.href !== before || k > 6)) { id = m[1]; break; } }
        await sleep(1600);
        if (!id || W[id]) continue;
        const t = document.querySelector('main').innerText;
        const ai = t.indexOf('About the job');
        const hdr = ai > 0 ? t.slice(Math.max(0, ai - 700), ai) : '';
        let e = t.indexOf('About the company', ai + 50); if (e < 0) e = ai + 9000;
        const desc = ai > 0 ? t.slice(ai, e) : '';
        const sal = (hdr.match(/[$€£][\d.,]+K?\/(yr|hr|mo)\s*-\s*[$€£][\d.,]+K?\/(yr|hr|mo)|[\d.,]+K? (EUR|GBP|USD)\/(yr|mo) - [\d.,]+K? (EUR|GBP|USD)\/(yr|mo)|[$€£][\d.,]+K?\/(yr|hr)/) || [''])[0];
        const work = (hdr.match(/\b(Remote|Hybrid|On-site)\b/) || [''])[0];
        let apply = '';
        const a = [...document.querySelectorAll('main a[href*="/safety/go/"]')].find(x => /apply/i.test(x.innerText || x.getAttribute('aria-label') || ''));
        if (a) { try { apply = decodeURIComponent(new URL(a.href).searchParams.get('url') || ''); } catch (er) {} }
        if (!apply && /Easy Apply/.test(hdr)) apply = 'EASY';
        const elig = [...desc.matchAll(/[^.\n]*(anywhere|worldwide|international|outside the (US|U\.S\.)|EMEA|Europe|European|\bEU\b|Estonia|must (be|reside|live)[^.\n]*(US|United States|U\.S\.|UK|Germany)|authori[sz]ed to work in the (US|United States|UK)|visa sponsorship|US-based|based in the (US|United States)|time ?zones?)[^.\n]*/gi)].map(x => x[0].trim().slice(0, 140)).slice(0, 3);
        const r = f({id, title, co, loc, date: '', src: tag}, '<div class="show-more-less-html__markup">' + desc.replace(/</g, ' ') + '</div>');
        W[id] = {id, t: title, c: co, l: loc, w: work, d: toDate(hdr), s: sal, a: apply, sc: r.score, v: r.variant, m: r.matched, dm: r.dom, g: r.gaps, fl: r.flags, y: r.yrs, el: elig, q: tag, dl: desc.length};
        window.__scrStatus.n++;
        if (window.__scrStatus.n % 5 === 0) localStorage.setItem('__cl_w', JSON.stringify(W));
        await sleep(900);
      }
      localStorage.setItem('__cl_w', JSON.stringify(W));
      window.__scrStatus.pages = pg + 1;
      const next = [...document.querySelectorAll('main button')].find(b => /^Next$/i.test((b.innerText || '').trim()) || /next/i.test(b.getAttribute('aria-label') || ''));
      if (!next || pg + 1 >= maxPages) break;
      next.click(); await sleep(4000);
    }
  } catch (er) { window.__scrStatus.err = String(er); }
  localStorage.setItem('__cl_w', JSON.stringify(W));
  window.__scrStatus.done = true;
  return window.__scrStatus;
}
