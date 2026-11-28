"""Extract conjecture environments / 'Conjecture' paragraphs from downloaded arXiv sources (untrusted data: read as text only)."""
import os, io, re, json, tarfile, gzip, sys
papers = {p['id'].split('v')[0]: p for p in json.load(open('arxiv/co_recent.json'))}
src = 'dl/arxiv_src'
out = []
def texts_from(fn):
    data = open(fn, 'rb').read()
    res = []
    try:
        tf = tarfile.open(fileobj=io.BytesIO(data), mode='r:*')
        for m in tf.getmembers():
            if m.isfile() and m.name.endswith(('.tex', '.ltx')) and m.size < 5_000_000:
                f = tf.extractfile(m)
                if f: res.append(f.read().decode('utf-8', 'replace'))
        return res
    except Exception:
        pass
    try:
        res.append(gzip.decompress(data).decode('utf-8', 'replace'))
        return res
    except Exception:
        pass
    try:
        t = data.decode('utf-8', 'replace')
        if '\\begin' in t: res.append(t)
    except Exception:
        pass
    return res
env_names = set()
for fn in sorted(os.listdir(src)):
    if not fn.endswith('.bin'): continue
    pid = fn[:-4]
    texts = texts_from(os.path.join(src, fn))
    full = '\n'.join(texts)
    # find theorem-like environments declared as Conjecture
    names = set(re.findall(r'\\newtheorem\*?\{(\w+)\}(?:\[[^\]]*\])?\{\s*Conjecture\s*\}', full))
    names |= {'conjecture', 'conj', 'Conjecture', 'conjec'}
    found = []
    for nm in names:
        for m in re.finditer(r'\\begin\{' + re.escape(nm) + r'\}(.*?)\\end\{' + re.escape(nm) + r'\}', full, re.S):
            body = ' '.join(m.group(1).split())
            if body not in found: found.append(body)
    # also 'open problem' / 'question' envs
    for nm in ('problem', 'question', 'openproblem', 'Problem', 'Question'):
        for m in re.finditer(r'\\begin\{' + nm + r'\}(.*?)\\end\{' + nm + r'\}', full, re.S):
            body = ' '.join(m.group(1).split())
            if len(body) < 1500 and ('?' in body or 'prove' in body.lower() or 'determine' in body.lower()):
                found.append('[Q] ' + body)
    if found:
        p = papers.get(pid, {})
        out.append({'id': pid, 'title': p.get('title', ''), 'cats': p.get('cats', []), 'conj': found})
json.dump(out, open('arxiv/conj_extracted.json', 'w'), indent=1)
print('papers with conjectures/questions:', len(out), 'of', len([f for f in os.listdir(src) if f.endswith('.bin')]))
