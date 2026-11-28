import json, os, time, urllib.request, sys
papers = json.load(open('arxiv/co_recent.json'))
os.makedirs('dl/arxiv_src', exist_ok=True)
for p in papers:
    pid = p['id']
    base = pid.split('v')[0] if 'v' in pid else pid
    fn = f'dl/arxiv_src/{base}.bin'
    if os.path.exists(fn) and os.path.getsize(fn) > 0:
        continue
    url = f'https://arxiv.org/e-print/{base}'
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'math-research-script'})
        data = urllib.request.urlopen(req, timeout=90).read()
        open(fn, 'wb').write(data)
    except Exception as e:
        open(fn + '.err', 'w').write(str(e))
    time.sleep(3.2)
print('done')
