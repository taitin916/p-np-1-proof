# Serving a 70B model to 10,000 users — serving configuration moves, model and demand stay fixed

*Date: 2026-12-22. Inputs: stated model/GPU sizes and the archive assumptions declared below. Every number below is produced by `compute.py`; nothing is typed by hand.*

---

## 1. Declaration (written before any result, then frozen)

- **Question (γ, goal):** Which serving configurations can hold 10,000 simultaneously generating users for a 70B model, and how many replicas and H100 GPUs does each require, when weights and KV cache must both fit in HBM?
- **Inclination (μ):** Toward the fewest total H100 GPUs, then toward higher precision when GPU count ties.
- **Archive (A):** 70B parameters; nominal weights FP16 140 GB, FP8 70 GB, INT4 35 GB. H100 HBM 80 GB per GPU, usable fraction 0.90 after runtime reserve. Reference architecture for KV cache: 80 layers, 8 KV heads, head dimension 128. KV dtype BF16 for FP16 weights and FP8 for FP8/INT4 weights. Primary context 4096 tokens per active user, sensitivity contexts 2048 and 8192 tokens. Aggregate decode ceiling 3000 tokens/s per replica and target 15 tokens/s per active user, giving a compute cap of 200 active users per replica. These are stated modelling assumptions, not measurements.
- **Reference / denominator (π):** 10,000 simultaneously generating users for deficiency; total H100 GPUs for efficiency comparisons.
- **Factor that moves:** Serving configuration, as one combined factor with levels FP16/FP8/INT4 crossed with tensor-parallel degree 1/2/4/8 H100s.
- **Factors held fixed:** 70B model, 10,000 active users, primary context 4096 tokens, usable HBM fraction, KV architecture, decode ceiling, and per-user token-rate target.
- **Test shape:** Efficiency, one-sided. A configuration is feasible only if weights fit usable HBM and at least one active user's KV cache fits the remaining pool; fleet size is then scaled by replicas.
- **Sign convention:** d = 1 − concurrent users per replica / 10000; positive d is shortfall for one replica, d = 0 exactly reaches the goal, negative d is excess capacity in one replica.
- **Line type:** Shortfall allowance, δmax greater than 0, because one replica is not expected to hold all 10,000 users.
- **δmax:** Entry lines 0.999, 0.99, 0.98, 0.95, and 0.90, corresponding to at least 10, 100, 200, 500, and 1000 concurrent users per replica.
- **Verification (V):** Independent recomputation of KV bytes from layers, KV heads, head dimension, dtype, and context; check weights plus allocated KV does not exceed usable HBM; check replicas multiplied by concurrent users reaches at least 10,000; reject any configuration passing a weights-only test but failing KV capacity.
- **Control:** A deliberate weights-only error that declares FP8 on one H100 sufficient because 70 GB is below 80 GB; the session must catch it through usable-HBM and KV-pool accounting.
- **Prediction:** FP16 on one H100 will not fit; FP16 on two will fit weights but be KV-starved; INT4 on one and FP8 or INT4 on two will be among the most GPU-efficient; no single replica will reach 10,000 active users, so the answer will be a replicated fleet rather than one node.
- **Losing condition:** The prediction loses if any single replica reaches 10,000 concurrent users at the primary context, or if FP16 on two H100s serves at least as many users per total GPU as INT4 on one H100.

---

## 2. Result: the map of entry points

| δmax line | Passing | What entered at this line |
|---:|---:|---|
| 0.900 | 0 / 12 | — |
| 0.950 | 0 / 12 | — |
| 0.980 | 5 / 12 | FP16 TP8, FP8 TP4, FP8 TP8, INT4 TP4, INT4 TP8 |
| 0.990 | 8 / 12 | FP16 TP4, FP8 TP2, INT4 TP2 |
| 0.999 | 9 / 12 | INT4 TP1 |

No configuration enters at δmax 0.90 or 0.95: under the declared compute cap, one replica holds at most 200 active users, so its deficiency against 10,000 cannot fall below 0.98. Five configurations enter exactly at 0.98, all compute-capped rather than KV-capped. Relaxing to 0.99 admits the 110–162-user configurations, and 0.999 admits INT4 on one H100. FP16 TP1 never enters because the weights do not fit; FP16 TP2 and FP8 TP1 remain outside every declared line because each holds only 2 users at the primary context.

Primary context 4096 tokens; KV per user is 1.342 GB for FP16 and 0.671 GB for FP8/INT4 under the declared architecture and KV dtypes.

| Configuration | Weights GB | KV pool GB | Users/replica | δ vs 10,000 | Replicas | Total H100s | Users/GPU |
|---|---:|---:|---:|---:|---:|---:|---:|
| FP16 TP1 | 140 | -68 | 0 | 1.0000 | — | — | 0.0 |
| FP16 TP2 | 140 | 4 | 2 | 0.9998 | 5000 | 10000 | 1.0 |
| FP16 TP4 | 140 | 148 | 110 | 0.9890 | 91 | 364 | 27.5 |
| FP16 TP8 | 140 | 436 | 200 | 0.9800 | 50 | 400 | 25.0 |
| FP8 TP1 | 70 | 2 | 2 | 0.9998 | 5000 | 5000 | 2.0 |
| FP8 TP2 | 70 | 74 | 110 | 0.9890 | 91 | 182 | 55.0 |
| FP8 TP4 | 70 | 218 | 200 | 0.9800 | 50 | 200 | 50.0 |
| FP8 TP8 | 70 | 506 | 200 | 0.9800 | 50 | 400 | 25.0 |
| INT4 TP1 | 35 | 37 | 55 | 0.9945 | 182 | 182 | 55.0 |
| INT4 TP2 | 35 | 109 | 162 | 0.9838 | 62 | 124 | 81.0 |
| INT4 TP4 | 35 | 253 | 200 | 0.9800 | 50 | 200 | 50.0 |
| INT4 TP8 | 35 | 541 | 200 | 0.9800 | 50 | 400 | 25.0 |

Context sensitivity, best configuration by total GPUs at each context:

| Context tokens | Best configuration | Users/replica | Replicas | Total H100s |
|---:|---|---:|---:|---:|
| 2048 | INT4 TP1 | 110 | 91 | 91 |
| 4096 | INT4 TP2 | 162 | 62 | 124 |
| 8192 | INT4 TP4 | 188 | 54 | 216 |

The direct answer is therefore not one H100 and not one node: at 4096-token context, INT4 with tensor parallelism 2 needs 62 replicas and 124 H100s under these assumptions; FP8 TP2 or INT4 TP1 needs 182 H100s; FP16 TP4 needs 364. Shorter 2048-token context drops the best fleet to 91 H100s (INT4 TP1), while 8192-token context raises it to 216 H100s (INT4 TP4).

---

## 3. Groups

| Group | Meaning | Cases |
|---|---|---|
| **A — use** | passed every lens, verified or measured | INT4 TP2 at 4096 context: 162 users/replica, 62 replicas, 124 H100s, verification pass |
| **B — test in reality first** | passed, under a stated condition | FP8 TP2 and INT4 TP1, 182 H100s each; FP16 TP4, 364 H100s, if FP16 quality is required |
| **C — avoid** | passed at least once, but wrong | FP8 TP1 under a weights-only reading: 70 GB appears to fit 80 GB, but usable HBM leaves only 2 GB KV pool and 2 users at 4096 context; FP16 TP2 likewise fits weights and serves only 2 users |
| **E — boundary** | honest failure; marks the map | FP16 TP1: 140 GB weights against 72 GB usable HBM, infeasible before KV cache |
| **Edge** | within 0.01 of a line; the unknown is decided here | INT4 TP2 at δ 0.9838, between the 0.98 compute-cap line and the 0.99 line; small changes in context, KV dtype, or decode ceiling move its fleet size first |

---

## 4. The factor that moved

| Factor moved | Verdicts flipped | Reading |
|---|---:|---|
| Serving configuration (precision × tensor-parallel degree) | 9 of 12 configurations pass δmax 0.999; 0 pass 0.95 | Configuration changes users/replica from 0 to the 200 compute cap and total fleet from infeasible or 10,000 H100s down to 124 |

The prediction held: FP16 TP1 did not fit, FP16 TP2 was KV-starved at 2 users, INT4 TP1 and FP8 TP2 tied at 182 total H100s, and INT4 TP2 was most GPU-efficient at 124. No single replica reached 10,000; the maximum was the declared 200-user compute cap. The losing condition did not occur: FP16 TP2 served 1.0 user/GPU against INT4 TP1 at 55.0 users/GPU. The control was caught: FP8 TP1 passes a weights-only test and fails the useful-capacity test once usable HBM and KV pool are counted.

---

## 5. New, fixed, still open

- **New:** A deficiency ladder for serving: δ against 10,000 users separates infeasible, KV-starved, KV-bound, and compute-capped configurations, and prices each in replicas and total H100s.
- **Fixed:** The weights-only fallacy. Fitting 70 GB of FP8 weights into an 80 GB H100 does not serve a crowd; after runtime reserve it leaves room for 2 active 4096-token users in this model.
- **Still open:** Measured throughput and quality on real hardware; prefix-cache sharing; prompt/output length distribution; speculative decoding; disaggregated prefill/decode; routing easy requests to smaller models; and whether 10,000 means connected users rather than simultaneously generating users.

---

## 6. Reservations, last

This is an arithmetic capacity model under declared assumptions, not a benchmark. The 3000 tokens/s decode ceiling, 15 tokens/s per user, 0.90 usable-HBM fraction, reference KV architecture, nominal quantized weight sizes, and full-context KV allocation for every active user drive the fleet counts; changing any of them changes the answer. Quantization quality loss, activation memory spikes, fragmentation, tensor-parallel communication, prefill cost, scheduling, and tail latency are not measured here. If most of the 10,000 users are connected but idle, or contexts are shorter, or prefix cache is shared, far fewer GPUs are needed; if all 10,000 truly generate long contexts at once, this is the scale the arithmetic demands. The equation is neither claimed 100% right nor shown 100% wrong by this session; it priced the shortfall, named the factor that moves it, and left a fleet size that a real benchmark can confirm or break. Try first; if a line is wrong, keep it and name the flawed line.

*The thesis awaits the world's acceptance.*
