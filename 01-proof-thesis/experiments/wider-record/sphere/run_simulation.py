#!/usr/bin/env python3
"""Sphere, threads, and keys: replay / wrong-goal / wrong-inclination simulation.

Model (declared, not a measurement of a deployed system):
- One receiving system with an archive of seen fingerprints and verdicts,
  a registry of licensed senders, and a set of allowed goals (tasks).
- A key is an equation: inclination = crossing, goal = the key's task,
  archive = its fingerprint (the sender's envelope / crossing licence).
- Arrival classes: legitimate first crossing, replay (same fingerprint),
  wrong goal, wrong inclination, unknown fingerprint (no licence),
  exact forged copy of an already-crossed key, altered copy.
- Three receiver arms:
  A) sphere-archive: instantaneous recognition against the archive, E = 1.
  B) no archive: format check only, E = 1, no memory of threads.
  C) deep audit: archive plus full re-verification of every arrival, E = 6.
- A separate first-use race experiment: a stolen key used before its owner.
"""
import hashlib
import json
import os
import random

SEED = 20261222
N_ARRIVALS = 120_000
N_SENDERS = 200
GOALS = ["read", "write", "open", "pay"]
CROSSING = "crossing"

CLASS_WEIGHTS = [
    ("legitimate", 0.55),
    ("replay", 0.15),
    ("wrong_goal", 0.08),
    ("wrong_inclination", 0.07),
    ("unknown_fingerprint", 0.08),
    ("forged_exact_copy", 0.04),
    ("altered_copy", 0.03),
]


def fingerprint(sender, request_id, inclination, goal):
    raw = f"{sender}|{request_id}|{inclination}|{goal}".encode()
    return hashlib.sha256(raw).hexdigest()[:16]


def make_stream(rng):
    senders = [f"system-{i:03d}" for i in range(N_SENDERS)]
    crossed = []  # keys that legitimately crossed, available for replay/copy
    stream = []
    classes = [c for c, _ in CLASS_WEIGHTS]
    weights = [w for _, w in CLASS_WEIGHTS]
    req = 0
    for _ in range(N_ARRIVALS):
        cls = rng.choices(classes, weights)[0]
        if cls in ("replay", "forged_exact_copy", "altered_copy") and not crossed:
            cls = "legitimate"
        if cls == "legitimate":
            req += 1
            s = rng.choice(senders)
            g = rng.choice(GOALS)
            key = dict(sender=s, request=req, inclination=CROSSING, goal=g,
                       fp=fingerprint(s, req, CROSSING, g), cls=cls, should_cross=True, envelope=True)
            crossed.append(key)
        elif cls in ("replay", "forged_exact_copy"):
            base = rng.choice(crossed)
            key = dict(base, cls=cls, should_cross=False)
        elif cls == "altered_copy":
            base = rng.choice(crossed)
            g = rng.choice([x for x in GOALS if x != base["goal"]])
            key = dict(base, cls=cls, goal=g, should_cross=False,
                       fp=fingerprint(base["sender"], base["request"], CROSSING, g), envelope=False)
        elif cls == "wrong_goal":
            req += 1
            s = rng.choice(senders)
            g = "admin"  # not an allowed task at this receiver
            key = dict(sender=s, request=req, inclination=CROSSING, goal=g,
                       fp=fingerprint(s, req, CROSSING, g), cls=cls, should_cross=False, envelope=True)
        elif cls == "wrong_inclination":
            req += 1
            s = rng.choice(senders)
            g = rng.choice(GOALS)
            mu = rng.choice(["observe", "store", "forward"])
            key = dict(sender=s, request=req, inclination=mu, goal=g,
                       fp=fingerprint(s, req, mu, g), cls=cls, should_cross=False, envelope=True)
        else:  # unknown_fingerprint: unlicensed sender, no envelope on record
            req += 1
            s = f"stranger-{rng.randrange(10**6)}"
            g = rng.choice(GOALS)
            key = dict(sender=s, request=req, inclination=CROSSING, goal=g,
                       fp=fingerprint(s, req, CROSSING, g), cls=cls, should_cross=False, envelope=False)
        stream.append(key)
    return senders, stream


def run_arm(stream, senders, arm):
    licensed = set(senders)
    archive = {}  # fingerprint -> verdict ("crossed" / "refused")
    stats = {}
    total_effort = 0
    for key in stream:
        cls = key["cls"]
        st = stats.setdefault(cls, dict(n=0, crossed=0, refused=0,
                                        false_accept=0, false_reject=0))
        st["n"] += 1
        if arm == "no_archive":
            # Format only: inclination and goal well-formed. No memory.
            verdict = (key["inclination"] == CROSSING and key["goal"] in GOALS)
            effort = 1
        else:
            # Instantaneous recognition: one boundary step, four checks.
            known_licence = key["sender"] in licensed and (
                arm == "public_fingerprint" or key["envelope"])
            seen_before = key["fp"] in archive
            verdict = (known_licence and not seen_before
                       and key["inclination"] == CROSSING
                       and key["goal"] in GOALS)
            archive[key["fp"]] = "crossed" if verdict else "refused"
            effort = 6 if arm == "deep_audit" else 1
        total_effort += effort
        if verdict:
            st["crossed"] += 1
            if not key["should_cross"]:
                st["false_accept"] += 1
        else:
            st["refused"] += 1
            if key["should_cross"]:
                st["false_reject"] += 1
    return dict(stats=stats, total_effort=total_effort,
                mean_effort=total_effort / len(stream),
                archive_records=len(archive))


def first_use_race(rng, trials=20_000, steal_rate=0.02):
    """A stolen key used before its owner: the copy crosses, the owner is
    then refused as a replay. The human door resolves the dispute at R > 0."""
    owner_refused = 0
    disputes = 0
    for _ in range(trials):
        if rng.random() < steal_rate:
            disputes += 1
            owner_refused += 1  # archive already holds the fingerprint
    return dict(trials=trials, steal_rate=steal_rate, disputes=disputes,
                owner_refused=owner_refused,
                owner_refused_rate=owner_refused / trials)


def main():
    rng = random.Random(SEED)
    senders, stream = make_stream(rng)
    results = {"seed": SEED, "arrivals": N_ARRIVALS, "senders": N_SENDERS,
               "arms": {}}
    for arm in ("sphere_archive", "public_fingerprint", "no_archive", "deep_audit"):
        results["arms"][arm] = run_arm(stream, senders, arm)
    results["first_use_race"] = first_use_race(rng)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)
    for arm, r in results["arms"].items():
        fa = sum(s["false_accept"] for s in r["stats"].values())
        fr = sum(s["false_reject"] for s in r["stats"].values())
        print(f"{arm}: mean E={r['mean_effort']:.3f} false_accept={fa} "
              f"false_reject={fr} archive_records={r['archive_records']}")
        for cls, s in r["stats"].items():
            print(f"  {cls}: n={s['n']} crossed={s['crossed']} refused={s['refused']}")
    print("race:", results["first_use_race"])


if __name__ == "__main__":
    main()
