#!/usr/bin/env python3
"""SAT methods comparison under the thesis frame.

Same instances, same required verdict. Effectiveness = least effort loss:
  loss(method, instance) = ops(method)/ops(best method on that instance) - 1
Ops = clause inspections under one declared model (DPLL scans, CDCL
propagations, WalkSAT clause checks, archive recognition price).
WalkSAT is incomplete: it can witness SAT but never prove UNSAT, so it is
eligible only for the SAT-witness goal, never for verdict goals.

The SATLIB files are not included in this repository.  For the
reader's reference only, the recorded SATLIB rows are in
../records-02-main-archive/data/sat_rows.json; this script does
not read that file.  Re-solving from scratch requires the reader
to place the SATLIB files in data/ themselves.  Generated
families always run. Seed fixed.
"""
import random, json, hashlib, statistics, os, tarfile, sys, time
sys.setrecursionlimit(10000)
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
rng = random.Random(20261222)
NODE_CAP = 20000
FLIP_CAP = 200000

# ---------------- DPLL with inclinations ----------------
import hashlib as _hashlib
def seed_of(name):
    return int(_hashlib.sha256(name.encode()).hexdigest()[:8], 16) % 10000

def dpll(clauses, n, inclination, seed=0):
    r = random.Random(seed)
    nodes = 0; scans = 0
    pos = [0]*(n+1); neg = [0]*(n+1); jw = [0.0]*(n+1)
    for c in clauses:
        w = 2.0**(-len(c))
        for l in c:
            if l > 0: pos[l] += 1
            else: neg[-l] += 1
            jw[abs(l)] += w
    def solve(assign):
        nonlocal nodes, scans
        nodes += 1
        if nodes > NODE_CAP: raise TimeoutError
        assign = assign[:]
        while True:
            unit = None; conflict = False; allsat = True
            for c in clauses:
                scans += 1
                sat = False; un = []
                for l in c:
                    v = assign[abs(l)]
                    if v == 0: un.append(l)
                    elif (v > 0) == (l > 0): sat = True; break
                if sat: continue
                allsat = False
                if not un: conflict = True; break
                if len(un) == 1: unit = un[0]
            if conflict: return None
            if allsat: return assign
            if unit is None: break
            assign[abs(unit)] = 1 if unit > 0 else -1
        unassigned = [i for i in range(1, n+1) if assign[i] == 0]
        if not unassigned: return assign
        if inclination == 'jw':
            var = max(unassigned, key=lambda i: jw[i])
        elif inclination == 'random':
            var = r.choice(unassigned)
        elif inclination == 'moms':
            # most occurrences in minimum-size unsatisfied clauses
            best = None; score = {}
            for c in clauses:
                scans += 1
                un = [l for l in c if assign[abs(l)] == 0]
                if any((assign[abs(l)] > 0) == (l > 0) for l in c if assign[abs(l)] != 0):
                    continue
                if not un: continue
                if best is None or len(un) < best:
                    best = len(un); score = {}
                if len(un) == best:
                    for l in un: score[abs(l)] = score.get(abs(l), 0) + 1
            var = max(unassigned, key=lambda i: score.get(i, 0))
        elif inclination == 'dynamic-jw':
            djw = [0.0]*(n+1)
            for c in clauses:
                scans += 1
                if any(assign[abs(l)] != 0 and (assign[abs(l)] > 0) == (l > 0) for l in c):
                    continue
                un = [l for l in c if assign[abs(l)] == 0]
                if un:
                    w = 2.0**(-len(un))
                    for l in un: djw[abs(l)] += w
            var = max(unassigned, key=lambda i: djw[i])
        else:
            var = max(unassigned, key=lambda i: pos[i]+neg[i])
        if inclination == 'opposite':
            first = -1 if pos[var] >= neg[var] else 1
        elif inclination == 'random':
            first = r.choice([1, -1])
        else:
            first = 1 if pos[var] >= neg[var] else -1
        for val in (first, -first):
            a2 = assign[:]; a2[var] = val
            res = solve(a2)
            if res is not None: return res
        return None
    try:
        sol = solve([0]*(n+1))
        return (sol is not None), sol, scans, nodes, False
    except TimeoutError:
        return None, None, scans, nodes, True

# ---------------- CDCL (VSIDS + 1UIP learning), optional phase saving ----------------
class CDCL:
    def __init__(self, clauses, n, phase_saving=False):
        self.clauses = [list(c) for c in clauses]; self.n = n
        self.activity = [0.0]*(n+1); self.decisions = 0; self.conflicts = 0
        self.propagations = 0; self.phase_saving = phase_saving
        self.saved_phase = [0]*(n+1)
        for c in clauses:
            for l in c: self.activity[abs(l)] += 1
    def ops(self): return self.propagations + self.decisions
    def solve(self):
        assign = [0]*(self.n+1); trail = []; level = [0]*(self.n+1)
        reason = [None]*(self.n+1); dl = 0; clauses = self.clauses
        def lit_val(l):
            v = assign[abs(l)]; return v if l > 0 else -v
        def propagate():
            changed = True
            while changed:
                changed = False
                for ci, c in enumerate(clauses):
                    self.propagations += 1
                    un = []; sat = False
                    for l in c:
                        v = lit_val(l)
                        if v == 1: sat = True; break
                        if v == 0: un.append(l)
                    if sat: continue
                    if not un: return ci
                    if len(un) == 1:
                        l = un[0]; assign[abs(l)] = 1 if l > 0 else -1
                        level[abs(l)] = dl; reason[abs(l)] = ci; trail.append(l)
                        changed = True
            return None
        while True:
            confl = propagate()
            if confl is not None:
                self.conflicts += 1
                if dl == 0: return False, None
                learnt = list(clauses[confl])
                while True:
                    cur = [l for l in learnt if level[abs(l)] == dl]
                    if len(cur) <= 1: break
                    cand = None
                    for l in reversed(trail):
                        if (l in learnt or -l in learnt) and level[abs(l)] == dl:
                            cand = abs(l); break
                    if cand is None or reason[cand] is None: break
                    rc = clauses[reason[cand]]
                    learnt = list({l for l in learnt if abs(l) != cand} |
                                  {l for l in rc if abs(l) != cand})
                for l in learnt: self.activity[abs(l)] += 1
                clauses.append(learnt)
                levels = sorted({level[abs(l)] for l in learnt if level[abs(l)] < dl},
                                reverse=True)
                bj = levels[0] if levels else 0
                while trail and level[abs(trail[-1])] > bj:
                    l = trail.pop()
                    if self.phase_saving: self.saved_phase[abs(l)] = assign[abs(l)]
                    assign[abs(l)] = 0; level[abs(l)] = 0; reason[abs(l)] = None
                dl = bj; continue
            if all(assign[i] != 0 for i in range(1, self.n+1)):
                return True, assign[:]
            var = max((i for i in range(1, self.n+1) if assign[i] == 0),
                      key=lambda i: self.activity[i])
            dl += 1; self.decisions += 1
            if self.phase_saving and self.saved_phase[var] != 0:
                l = var if self.saved_phase[var] > 0 else -var
            else:
                pos = sum(1 for c in clauses for x in c if x == var)
                neg = sum(1 for c in clauses for x in c if x == -var)
                self.propagations += len(clauses)
                l = var if pos >= neg else -var
            assign[var] = 1 if l > 0 else -1; level[var] = dl
            reason[var] = None; trail.append(l)

# ---------------- WalkSAT (incomplete, SAT witness only) ----------------
def walksat(clauses, n, seed=0, p=0.5):
    r = random.Random(seed)
    assign = [0] + [r.choice([1, -1]) for _ in range(n)]
    occ = [[] for _ in range(n+1)]
    for ci, c in enumerate(clauses):
        for l in c: occ[abs(l)].append(ci)
    def clause_sat(ci):
        return any((assign[abs(l)] > 0) == (l > 0) for l in clauses[ci])
    checks = 0; flips = 0
    unsat = [ci for ci in range(len(clauses)) if not clause_sat(ci)]
    checks += len(clauses)
    while unsat and flips < FLIP_CAP:
        ci = r.choice(unsat)
        cands = [abs(l) for l in clauses[ci]]
        if r.random() < p:
            var = r.choice(cands)
        else:
            best = None; best_break = None
            for var in cands:
                br = 0
                for cj in occ[var]:
                    checks += 1
                    if clause_sat(cj):
                        assign[var] = -assign[var]
                        if not clause_sat(cj): br += 1
                        assign[var] = -assign[var]
                if best_break is None or br < best_break:
                    best_break = br; best = var
            var = best
        assign[var] = -assign[var]; flips += 1
        unsat = [cj for cj in range(len(clauses)) if not clause_sat(cj)]
        checks += len(clauses)
    return (len(unsat) == 0), assign if not unsat else None, checks, flips

def fingerprint(clauses):
    canon = sorted(tuple(sorted(c)) for c in clauses)
    return hashlib.sha256(repr(canon).encode()).hexdigest(), max(1, len(repr(canon))//8)

def parse_cnf(text):
    clauses = []; n = 0
    for line in text.splitlines():
        line = line.strip()
        if not line or line[0] in 'c%': continue
        if line.startswith('p'):
            n = int(line.split()[2]); continue
        nums = [int(x) for x in line.split() if x.lstrip('-').isdigit()]
        if nums and nums[-1] == 0: nums = nums[:-1]
        if nums: clauses.append(nums)
    return n, clauses

def load_satlib(fname, count):
    for base in (os.path.join(ROOT, 'data'),):
        path = os.path.join(base, fname)
        if os.path.exists(path):
            out = []
            with tarfile.open(path) as t:
                names = sorted(m.name for m in t.getmembers() if m.name.endswith('.cnf'))
                step = max(1, len(names)//count)
                for name in names[::step][:count]:
                    n, cls = parse_cnf(t.extractfile(name).read().decode(errors='ignore'))
                    out.append((os.path.basename(name), n, cls))
            return out
    return []

def gen_random(n, ratio, planted=False):
    m = int(n*ratio); cls = []; sol = [rng.choice([1, -1]) for _ in range(n+1)]
    while len(cls) < m:
        vs = rng.sample(range(1, n+1), 3)
        c = [v if rng.random() < 0.5 else -v for v in vs]
        if planted and not any((sol[abs(l)] > 0) == (l > 0) for l in c): continue
        cls.append(c)
    return n, cls

def gen_php(pigeons, holes):
    def v(p, h): return p*holes + h + 1
    cls = []
    for p in range(pigeons): cls.append([v(p, h) for h in range(holes)])
    for h in range(holes):
        for p1 in range(pigeons):
            for p2 in range(p1+1, pigeons): cls.append([-v(p1, h), -v(p2, h)])
    return pigeons*holes, cls

def gen_colouring(nodes=14, edges_p=0.35, colours=3):
    def v(i, c): return i*colours + c + 1
    cls = []
    for i in range(nodes):
        cls.append([v(i, c) for c in range(colours)])
        for c1 in range(colours):
            for c2 in range(c1+1, colours): cls.append([-v(i, c1), -v(i, c2)])
    for i in range(nodes):
        for j in range(i+1, nodes):
            if rng.random() < edges_p:
                for c in range(colours): cls.append([-v(i, c), -v(j, c)])
    return nodes*colours, cls

def verify(clauses, sol):
    return sol is not None and all(
        any((sol[abs(l)] > 0) == (l > 0) for l in c) for c in clauses)

families = {}
for fam, fname, cnt, sat in (('SATLIB-uf50', 'uf50-218.tar.gz', 20, True),
                             ('SATLIB-uuf50', 'uuf50-218.tar.gz', 20, False),
                             ('SATLIB-uf75', 'uf75-325.tar.gz', 6, True),
                             ('SATLIB-uuf75', 'uuf75-325.tar.gz', 6, False)):
    got = load_satlib(fname, cnt)
    if got: families[fam] = [(nm, n, c, sat) for nm, n, c in got]
for ratio in (3.0, 4.26, 5.0):
    fam = []
    for i in range(15):
        n, cls = gen_random(50, ratio)
        s, _ = CDCL(cls, n).solve(); fam.append((f'rand50-r{ratio}-{i}', n, cls, s))
    families[f'random50-ratio{ratio}'] = fam
fam = []
for i in range(15):
    n, cls = gen_random(75, 4.26, planted=True)
    fam.append((f'planted75-{i}', n, cls, True))
families['planted75'] = fam
families['pigeonhole'] = [(f'php{p}-{p-1}',) + gen_php(p, p-1) + (False,)
                          for p in (5, 6, 7, 8)]
fam = []
for i in range(15):
    n, cls = gen_colouring()
    s, _ = CDCL(cls, n).solve(); fam.append((f'colour-{i}', n, cls, s))
families['colouring3'] = fam

METHODS = ['dpll-majority', 'dpll-jw', 'dpll-moms', 'dpll-dynamic-jw',
            'dpll-opposite', 'dpll-random', 'cdcl', 'cdcl-phase-saving']
results = {'seed': 20261222, 'node_cap': NODE_CAP,
           'families': {k: {'instances': len(v), 'sat': sum(1 for x in v if x[3])}
                        for k, v in families.items()},
           'first_solve': {}, 'repeated': {}, 'walksat_sat_witness': {}}

for fam, insts in families.items():
    t0 = time.time()
    rows = []
    for name, n, cls, expected in insts:
        row = {'name': name, 'sat': expected, 'ops': {}, 'capped': []}
        for meth in METHODS:
            if meth.startswith('dpll-'):
                sat, sol, ops, nodes, capped = dpll(
                    cls, n, meth[5:], seed=seed_of(name))
                if capped:
                    row['capped'].append(meth); row['ops'][meth] = None; continue
                assert sat == expected, (fam, name, meth, sat, expected)
                if sat: assert verify(cls, sol), (fam, name, meth)
                row['ops'][meth] = ops
            else:
                s = CDCL(cls, n, phase_saving=(meth == 'cdcl-phase-saving'))
                sat, sol = s.solve()
                assert sat == expected, (fam, name, meth)
                if sat: assert verify(cls, sol), (fam, name, meth)
                row['ops'][meth] = s.ops()
        # WalkSAT: SAT witness goal only
        if expected:
            found, sol, checks, flips = walksat(cls, n, seed=seed_of(name))
            if found: assert verify(cls, sol), (fam, name, 'walksat')
            row['walksat'] = {'found': found, 'ops': checks, 'flips': flips}
        # repeated presentations: archive vs warm CDCL vs resolve (CDCL cold)
        fp, rec = fingerprint(cls)
        cold = row['ops']['cdcl']
        warm = CDCL(cls, n); warm_ops = []
        for _ in range(20):
            bsat, _ = warm.solve(); assert bsat == expected
            warm_ops.append(warm.ops()); warm.propagations = 0; warm.decisions = 0
        row['repeated'] = {
            'recognition_ops': rec, 'cold_cdcl_ops': cold,
            'warm_median_ops': statistics.median(warm_ops[1:]),
            'archive_ratio20': round((cold + rec*20) / (warm_ops[0] +
                                     statistics.median(warm_ops[1:])*19), 3)}
        rows.append(row)
    # effort loss per method: ops / best ops on same instance - 1 (capped = loss inf, counted)
    summary = {}
    for meth in METHODS:
        losses = []; wins = 0; capped = 0
        for row in rows:
            vals = [v for v in row['ops'].values() if v is not None]
            best = min(vals)
            if row['ops'][meth] is None:
                capped += 1; continue
            losses.append(row['ops'][meth]/best - 1)
            if row['ops'][meth] == best: wins += 1
        summary[meth] = {
            'median_effort_loss': round(statistics.median(losses), 3) if losses else None,
            'mean_effort_loss': round(statistics.mean(losses), 3) if losses else None,
            'median_ops': statistics.median([r['ops'][meth] for r in rows
                                             if r['ops'][meth] is not None]),
            'wins': f'{wins}/{len(rows)}', 'capped': capped}
    ranked = sorted(METHODS, key=lambda m: (summary[m]['capped'] > 0,
                                            summary[m]['median_effort_loss']
                                            if summary[m]['median_effort_loss'] is not None
                                            else 1e18))
    ws = [r['walksat'] for r in rows if 'walksat' in r]
    results['first_solve'][fam] = {'summary': summary, 'ranking': ranked, 'rows': rows}
    results['repeated'][fam] = {
        'median_archive_ratio20': round(statistics.median(
            [r['repeated']['archive_ratio20'] for r in rows]), 3),
        'median_recognition_ops': statistics.median(
            [r['repeated']['recognition_ops'] for r in rows]),
        'median_warm_ops': statistics.median(
            [r['repeated']['warm_median_ops'] for r in rows])}
    if ws:
        results['walksat_sat_witness'][fam] = {
            'found': f"{sum(1 for w in ws if w['found'])}/{len(ws)}",
            'median_ops': statistics.median([w['ops'] for w in ws]),
            'median_flips': statistics.median([w['flips'] for w in ws])}
    print(fam, 'ranking', ranked, 'archive20',
          results['repeated'][fam]['median_archive_ratio20'],
          f'{time.time()-t0:.1f}s', flush=True)

out = os.path.join(HERE, 'results.json')
json.dump(results, open(out, 'w'), indent=1)
print('written', out)
