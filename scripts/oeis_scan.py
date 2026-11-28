"""Scan OEIS search results (JSON) for lines containing 'conjecture'.
Usage: python oeis_scan.py "<query>" <max_pages> <outfile>
"""
import json, sys, time, urllib.request, urllib.parse, re, os

q = sys.argv[1]; maxp = int(sys.argv[2]); out = sys.argv[3]
cache = os.path.join(os.path.dirname(out), 'cache'); os.makedirs(cache, exist_ok=True)
res = []
for p in range(maxp):
    fn = os.path.join(cache, re.sub(r'[^A-Za-z0-9]+', '_', q) + '_' + os.environ.get('OSORT','relevance') + f'_{p}.json')
    if os.path.exists(fn):
        data = open(fn).read()
    else:
        url = 'https://oeis.org/search?' + urllib.parse.urlencode({'q': q, 'fmt': 'json', 'start': 10*p, 'sort': os.environ.get('OSORT','relevance')})
        req = urllib.request.Request(url, headers={'User-Agent': 'math-research-script'})
        try:
            data = urllib.request.urlopen(req, timeout=60).read().decode()
        except Exception as e:
            print('ERR', e); break
        open(fn, 'w').write(data)
        time.sleep(1.0)
    try:
        js = json.loads(data)
    except Exception:
        break
    if not js:
        break
    for e in js:
        lines = []
        for fld in ('comment', 'formula', 'example'):
            for l in e.get(fld, []) or []:
                if re.search(r'conjectur', l, re.I):
                    lines.append(f'[{fld}] ' + l)
        if lines:
            res.append((e['number'], e['name'], e.get('time',''), e.get('keyword',''), lines, e.get('link', [])))
with open(out, 'w') as f:
    for num, name, t, kw, lines, links in res:
        f.write(f'=== A{num:06d}: {name}  [{t[:10]}] kw={kw}\n')
        for l in lines:
            f.write('   ' + l[:600] + '\n')
print(len(res), 'entries with conjecture lines')
