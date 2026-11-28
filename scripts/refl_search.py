"""Search for permutations in Av(3421,4312) with isomorphic inversion graphs but different cycle types."""
import sys, time
from collections import defaultdict
import networkx as nx

def can_insert_max(p, i):
    # insert new max M at position i (0..n). Check new 3421 (M as '4' at pos i: exists a<i, c<d>i... values p[a] > p[c] > p[d] with c,d after i)
    n = len(p)
    pre = p[:i]; post = p[i:]
    if pre and len(post) >= 2:
        mx = max(pre)
        # need inversion (x,y) in post with x > y and mx > x  -> exists c<d in post, post[c]>post[d], post[c] < mx
        # i.e. some post[c] < mx having a smaller element after it
        mn_after = [0]*len(post)
        m = 10**9
        for j in range(len(post)-1, -1, -1):
            mn_after[j] = m
            m = min(m, post[j])
        for j in range(len(post)-1):
            if post[j] < mx and mn_after[j] < post[j]:
                return False
    # new 4312: M then a 312 pattern after it
    if len(post) >= 3:
        # detect 312 in post: exists j<k<l with post[k] < post[l] < post[j]
        # scan: for each l, need j<k<l with post[k] < post[l] < post[j]
        L = len(post)
        for k in range(1, L-1):
            left_max = max(post[:k])
            if left_max <= post[k]: continue
            for l in range(k+1, L):
                if post[k] < post[l] < left_max:
                    # need some j<k with post[j] > post[l]; left_max > post[l] suffices
                    return False
    return True

def cycle_type(p):
    n = len(p); seen = [False]*n; ct = []
    for s in range(n):
        if not seen[s]:
            c = 0; x = s
            while not seen[x]:
                seen[x] = True; x = p[x]-1; c += 1
            ct.append(c)
    return tuple(sorted(ct))

def wl_hash(p, rounds=3):
    n = len(p)
    adj = [[j for j in range(n) if (j < i and p[j] > p[i]) or (j > i and p[j] < p[i])] for i in range(n)]
    col = [len(a) for a in adj]
    for _ in range(rounds):
        sig = [(col[i], tuple(sorted(col[j] for j in adj[i]))) for i in range(n)]
        mp = {s: k for k, s in enumerate(sorted(set(sig)))}
        col = [mp[s] for s in sig]
        # keep canonical multiset of signatures as part of hash
    return (tuple(sorted(sig)),)

def graph_of(p):
    n = len(p); G = nx.Graph(); G.add_nodes_from(range(n))
    for i in range(n):
        for j in range(i+1, n):
            if p[i] > p[j]: G.add_edge(i, j)
    return G

NMAX = int(sys.argv[1])
level = [(1,)]
for n in range(2, NMAX+1):
    t0 = time.time()
    new = []
    for p in level:
        for i in range(len(p)+1):
            if can_insert_max(p, i):
                new.append(p[:i] + (n,) + p[i:])
    level = new
    groups = defaultdict(lambda: defaultdict(list))
    for p in level:
        groups[wl_hash(p)][cycle_type(p)].append(p)
    found = 0
    for h, byct in groups.items():
        if len(byct) > 1:
            cts = list(byct.keys())
            # exact isomorphism test between representatives of different cycle types (check all reps pairwise, limited)
            for a in range(len(cts)):
                for b in range(a+1, len(cts)):
                    for p in byct[cts[a]][:20]:
                        for q in byct[cts[b]][:20]:
                            if nx.is_isomorphic(graph_of(p), graph_of(q)):
                                print('COUNTEREXAMPLE n=%d' % n, p, cts[a], q, cts[b], flush=True)
                                found += 1
                                break
                        if found: break
                    if found: break
    print(f'n={n}: |class|={len(level)}, hash groups={len(groups)}, mixed-ct groups={sum(1 for h in groups if len(groups[h])>1)}, counterexamples={found}, {time.time()-t0:.1f}s', flush=True)
