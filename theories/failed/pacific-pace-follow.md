# T-5205 · Hunting sperm whales off western Canada do not measurably follow or forecast a companion's click pace

Sperm whales foraging in the deep ocean produce steady trains of echolocation clicks roughly once every half to one second. When two whales are recorded at the same time, they often click at similar speeds — off California ([T-1979](../../discoveries/pacific-pace.md)), off eastern Canada ([T-4020](../../discoveries/pace-hours-canada.md)), and in the Atlantic ([T-2331](../../discoveries/neighbour-forecast.md)). That similarity has two competing explanations: either one whale actively listens and adjusts its click pace to a companion's clicks in real time, or both whales simply hunt in the same water, depth, and prey layer without reacting to each other.

We tested that distinction on a year of recordings from four seafloor four-hydrophone arrays off British Columbia ([S-ONC-BOX](../../SOURCES.md#s-onc-box-ocean-networks-canada-box-arrays), 2024; click tracks built by `@abarsegov` in [T-4259](../../discoveries/shared-course-pacific.md)). Those 2024 recordings had previously been scored only for horizontal swimming direction ([T-4259](../../discoveries/shared-course-pacific.md), [T-4368](../../discoveries/pacific-neighbours.md)), never for click pace or listener pace forecasts.

**Verdict: `NOT_SUPPORTED` (all sample floors met).** Across `2,089` 10-second pace steps (`1,813` target moments across `25` merged multi-day runs) and `2,826` 60-second forecasts (`2,011` target moments across `28` runs; `2,469` hour-matched across `22` runs), none of the four pre-registered tests detected a companion effect. Once a whale's own strictly earlier click pace is accounted for (`+40.18%` out-of-sample forecast skill over a minute), adding a simultaneous companion's earlier clicks saved only **`+0.087% ± 0.174%`** compared with adding a non-simultaneous whale recorded 10 minutes to 3 hours away at the same observatory (`p_1 = 0.3149`, `98.75% CI [−0.450%, +0.624%]`). Over 10-second steps, companion pace changes did not predict the listener's next change (`−0.017 ± 0.018`, `p = 0.3549`, shift `p = 0.3993`), and 10-second convergence was absent against both a same-hour non-simultaneous whale (`+0.004 ± 0.013`, `p = 0.7473`) and a time-shifted bin of the same companion (`−0.009 ± 0.007`, `p = 0.2489`).

**Shared pace with no detected moment-specific effect.** On the same tracks (non-voting context benchmark), simultaneous whales separated by `15°–45°` did click at modestly correlated paces (`r = +0.259`, `95% CI [+0.005, +0.514]`), fading beyond `45°` (`+0.086`) — mirroring T-4259's `<= 45°` shared-course pattern. Yet even when restricted post hoc to `15°–45°` pairs, moment-specific following and 60-second forecasting remained indistinguishable from zero.

- **Owner and verification:** `@iegorov553` with Antigravity (Gemini) · [#5205](https://github.com/DenisSergeevitch/whales2human/pull/5205).
- **Pre-scoring freeze:** Frozen [plan](../../experiments/pacific-pace-follow/plan.md), [inputs manifest](../../experiments/pacific-pace-follow/inputs.sha256), blinded calibration ([power.py](../../experiments/pacific-pace-follow/power.py), [power.txt](../../experiments/pacific-pace-follow/power.txt)), and [scorer](../../experiments/pacific-pace-follow/score.py) committed at `e9d8c8f0f6156a3db8b18944fb1ce022f5a7d6e5` and opened as Draft PR `#5205` before inspecting any real click interval.
- **Cutoff invariance & independent check:** Pre-cutoff pair features were unchanged by future perturbations across `400` synthetic and `100` real-data pair-cutoffs ([score.txt](../../experiments/pacific-pace-follow/score.txt)). A zero-dependency standard-library rebuild ([check.py](../../experiments/pacific-pace-follow/check.py), written from `plan.md` alone without importing `score.py`) checked counts, exclusions and `102` scalar metrics against [results.json](../../experiments/pacific-pace-follow/results.json) (`CHECK_PASS`, `max_abs_diff = 8.904e-13`, [check.txt](../../experiments/pacific-pace-follow/check.txt)).
- **Related guide and closest results:** [Movement and hunting listener guide](../current/listener-summary.md) · [T-1171](../current/side-by-side.md) / [T-3363](pace-cutoff.md) (Hawaii `S08`) · [T-2331](../../discoveries/neighbour-forecast.md) / [T-4424](../../experiments/pace-bearing-scope/README.md) / [T-4429](../current/own-other-adeon.md) (Atlantic `SADEON`/`S-AEON`) · [T-1979](../../discoveries/pacific-pace.md) (California) · [T-4020](../../discoveries/pace-hours-canada.md) (eastern Canada).

## What was tested and how many cases qualified

All `31` committed multi-whale click files (`experiments/pacific-boxes/gate/clicks-{BACNH,CQSH,CBCH,KEMFH}-*.csv.gz`, pinned in [`inputs.sha256`](../../experiments/pacific-pace-follow/inputs.sha256)) were read from the four Ocean Networks Canada cabled box arrays: Barkley Canyon (`BACNH`, `641 m`), Clayoquot Slope (`CQSH`, `1,314 m`), Cascadia Basin (`CBCH`, `2,657 m`), and Main Endeavour Field (`KEMFH`, `2,195 m`).

- **Raw clicks and tracks:** `410,270` `kept` clicks (`3,123` upstream echo/repeat rows excluded: `2,183` `repeats 0`, `288` `repeats 1`, `652` `repeats 2`) forming `1,040` kept tracks across `396` multi-whale 10-minute stretches (all `1,040` had `>= 20` regular hunting-click intervals; overall track median ICI `0.692 s`, IQR `0.632–0.760 s`).
- **Pair features at cutoff `t_s`:** Clicks were deduplicated at `> 120 ms` (`together.py` rule) and summarized strictly inside half-open bins `[a_s, b_s)` (`0.30–2.00 s` hunting intervals within `±25%` of the bin median; `>= 5` regular intervals per 10 s bin, `>= 10` per 60 s bin). Pairs required causal pre-cutoff bearings separated by `>= 15°`, zero shared clicks within `±5 ms`, and passing the strictly pre-cutoff prefix-echo screen.
- **10-second dataset (`T1`–`T3`):** `2,089` scored companion-moment rows (`1,813` distinct target moments, `367` unordered pairs, `167` stretches, `56` UTC dates, `25` merged consecutive-day runs; Kish `G_eff = 10.23`, `df_eff = 9.23`), with `1,890` hour-matched rows across `21` runs. Exclusions after valid pre-cutoff pace bins: `2,670` `< 15°` separation, `823` missing listener target bin, `386` pre-cutoff step `> 0.30`, `92` target step `> 0.30`, `0` shared `±5 ms` clicks, `0` prefix echoes.
- **60-second dataset (`T4`):** `2,826` scored companion-moment rows (`2,011` distinct target moments, `503` unordered pairs, `215` stretches, `63` UTC dates, `28` merged runs), with `2,469` hour-matched rows across `22` runs (`G_eff = 10.24`, `df_eff = 9.24`). Exclusions: `2,078` `< 15°` separation, `662` missing listener target bin, `2` causal prefix echoes, `0` shared `±5 ms` clicks.
- **Dominant cluster:** Merged run `9` (`2024-03-16` through `2024-03-21`) accounted for `20.0%` of 10-second weight.

## Primary 4-test family (Bonferroni `alpha_each = 0.0125`, Kish `df_eff`)

To control false alarms under shared encounter pace (`2.8%–4.8%` FWER across `H0` worlds in [`power.txt`](../../experiments/pacific-pace-follow/power.txt)), all four primary tests used leave-one-merged-run-out jackknife SEs, Kish effective `df_eff = max(2, G_eff − 1)`, and noise-matched 1-to-1 single-bin controls.

| Primary test | Estimate | Jackknife SE | `t` (`df_eff`) | `p`-value | `95%` CI | `98.75%` CI | Gate (`<= 0.0125` / `<= 0.00625`) |
| --- | ---: | ---: | ---: | ---: | --- | --- | --- |
| **T1 · 10 s Follow** (`Δp_A -> Δp_B`) | `−0.01716` | `0.01762` | `−0.974` (`9.23`) | `0.3549` (shift `0.3993`) | `[−0.05686, +0.02254]` | `[−0.07164, +0.03732]` | Fail |
| **T2 · 10 s Converge (moment, `A − H`)** | `+0.00437` | `0.01315` | `+0.332` (`8.94`) | `0.7473` | `[−0.02536, +0.03410]` | `[−0.03651, +0.04524]` | Fail |
| **T3 · 10 s Converge (dynamic, `A − Shifted A`)** | `−0.00872` | `0.00708` | `−1.231` (`9.23`) | `0.2489` | `[−0.02468, +0.00725]` | `[−0.03062, +0.01319]` | Fail |
| **T4 · 60 s Forecast (moment, `Own+A` vs `Own+H`)** | `+0.087%` | `0.174%` | `+0.499` (`9.24`) | `0.3149` (1-sided) | `[−0.305%, +0.478%]` | `[−0.450%, +0.624%]` | Fail |

In `T2`, both simultaneous companion (`b_A = −0.00991`) and hour-mate (`b_H = −0.01428`) slopes were slightly negative and indistinguishable from zero. In `T3`, shifted companion pace had slope `−0.00021` against simultaneous `−0.00893`.

## Direct benchmarks beside earlier studies (no vote)

| Comparison | Observed here (`S-ONC-BOX`) | Closest earlier study |
| --- | --- | --- |
| Raw 10 s Converge (`T-1171` form) | `−0.00893 ± 0.00552` (`p = 0.1394`) | [T-1171](../current/side-by-side.md) Hawaii: `−0.009 ± 0.006` (`p = 0.15`) |
| 60 s CV: `Own` vs training mean | `+40.18%` (`[+27.61%, +52.75%]`) | Strong own-past autocorrelation |
| 60 s CV: `Companion-alone` vs mean | `+1.38%` (`[−1.26%, +4.01%]`) | [T-2331](../../discoveries/neighbour-forecast.md) Atlantic: `+0.5%` alone |
| 60 s CV: `Own + A` vs `Own` (rel. to Own) | `+0.324%` (`[−0.321%, +0.970%]`) | Shrinks to `+0.087%` against `Own + HourMate` (`T4`) |
| 60 s CV: `Own + A` vs `Own` (mean scale) | `+0.194%` (`[−0.187%, +0.575%]`) | [T-2331](../../discoveries/neighbour-forecast.md) Atlantic: `−0.4%` beside own past |
| 60 s CV: `Own + GroupMean(A)` vs `Own` | `+0.384%` (`[−0.365%, +1.134%]`) | Not distinguishable from zero |

## Rival, sensitivity, site, and counterexample checks

- **Dominant-run removal (`run 9`, `20.0%` of 10 s weight):** All four tests remain null: `T1 = −0.02195` (`p = 0.2955`), `T2 = +0.00872` (`p = 0.6389`), `T3 = −0.00732` (`p = 0.4429`), `T4 = +0.059%` (`p_1 = 0.4048`).
- **Time-order / future-cue controls:** Past minus future 10 s follow was `+0.01772` (`past = −0.02903`, `future = −0.04675`, `p = 0.4963`, `n = 1,031`); simultaneous same-bin pace-change correlation was `+0.04379 ± 0.03163` (`p = 0.1986`, `n = 1,434`); past minus future 10 s converge was `−0.01820` (`past = −0.01117`, `future = +0.00704`, `p = 0.1803`, `n = 1,495`).
- **Weighting, clustering, and clipping sensitivities (`T1`):** Equal-merged-run weight `−0.06858` (`p = 0.1017`); per-site consecutive-day runs SE `0.01881` (`p = 0.3808`); unclipped (`n = 2,459` rows without the `0.30` glitch screen) `−0.01538` (`p = 0.4598`).
- **Per-site breakdown:**

| Observatory | `n_10s` (`runs`) | `T1 Follow` | `T2 cMom` | `T3 cDyn` | `n_60s` (`matched`) | `T4 skM` (`Own+A` vs `Own`) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `BACNH` (Barkley Canyon, `641 m`) | `1,416` (`19`) | `−0.0249` | `+0.0177` | `−0.0033` | `1,825` (`1,664`) | `−0.20% ± 0.19%` (`−0.31%`) |
| `CQSH` (Clayoquot Slope, `1,314 m`) | `555` (`12`) | `+0.0389` | `−0.0110` | `−0.0114` | `810` (`640`) | `+2.05% ± 0.57%` (`+0.61% ± 0.37%`) |
| `CBCH` (Cascadia Basin, `2,657 m`) | `28` (`4`) | `−0.2783` | `n/a` | `−0.0054` | `120` (`n/a`) | `n/a` |
| `KEMFH` (Endeavour, `2,195 m`) | `90` (`3`) | `−0.1065` | `n/a` | `−0.0751` | `71` (`65`) | `+4.19% ± 3.58%` (`−0.85% ± 2.17%`) |

Post-hoc inspection of the two positive site `T4` numbers clarifies their origin: at `KEMFH` (`3` runs, `65` matched rows), `Own + A` actually *hurt* `Own` (`−0.85%`), and a single run drove `+4.32%` because `Own + HourMate` overfit on two tiny training runs; at `CQSH` (`10` runs, `df_eff = 3.5`), `Own + A` vs `Own` was modest (`+0.61% ± 0.37%`), while `Own + HourMate` degraded `Own` by `−1.44%` across two runs, and both 10-second convergence tests (`T2 = −0.0110`, `T3 = −0.0114`) were negative.

- **Concrete individual counterexamples:**
  - *Largest 60 s forecast miss (`Own + A` worse than `Own + HourMate`):* `BACNH 20240313T170000` minute `m = 8`, listener track `2`, companion track `0` (`sep = 26.3°`): both whales clicked rapidly in minute `7` (`p_B = −0.8831`, `p_A = −0.9378`, `~0.40 s` ICI), yet listener `2` slowed sharply to `p_B = −0.2040` (`0.815 s`) in minute `8` while the hour-mate sat at `p_H = −0.3930`.
  - *Largest opposite-direction 10 s steps:* `BACNH 20240317T192000 b=26` (`B=0, A=2, 37.0°`: `Δp_A = −0.290`, `Δp_B = +0.265`); `BACNH 20240830T192000 b=16` (`B=1, A=0, 23.5°`: `Δp_A = +0.231`, `Δp_B = −0.248`); `BACNH 20240317T192000 b=47` (`B=2, A=0, 36.9°`: `Δp_A = +0.289`, `Δp_B = −0.178`); `CBCH 20240214T044000 b=37` (`B=1, A=0, 24.7°`: `Δp_A = +0.262`, `Δp_B = −0.186`); `BACNH 20240527T000000 b=4` (`B=0, A=1, 35.1°`: `Δp_A = −0.145`, `Δp_B = +0.280`).

## Context benchmark: shared click pace in `S-ONC-BOX` (no vote)

| Stratum (tracks with `>= 20` regular intervals, `n = 1,040`) | Intraclass likeness `r` (`95%` CI) | Pairs | Merged runs |
| --- | ---: | ---: | ---: |
| Simultaneous (`>= 15°`, all) | `+0.181` (`[−0.079, +0.441]`) | `601` | `31` |
| Simultaneous (`15°–45°`) | `+0.259` (`[+0.005, +0.514]`) | `330` | `26` |
| Simultaneous (`> 45°`) | `+0.086` (`[−0.234, +0.405]`) | `271` | `24` |
| Simultaneous (`2` tracks in stretch) | `−0.008` (`[−0.409, +0.393]`) | `110` | `27` |
| Simultaneous (`3+` tracks in stretch) | `+0.223` (`[−0.040, +0.486]`) | `491` | `23` |
| Same site, `10 min – 3 h` apart (`>= 30°`) | `+0.151` (`[−0.095, +0.396]`) | `1,553` | `23` |
| Same site, `1–3` days apart | `+0.275` (`[−0.122, +0.671]`) | `9,836` | `22` |
| Same site, `> 3` days apart | `+0.020` (`[−0.218, +0.258]`) | `242,047` | `42` |

## Exploratory post-hoc diagnostics (does not alter frozen verdict)

1. **Near-bearing (`15°–45°`) vs far-bearing (`> 45°`) pairs:** Because both T-4259 shared course and our context shared-pace correlation concentrated in pairs `15°–45°` apart, we checked `T1`–`T4` separately inside `15°–45°` (`n_10s = 1,083`, `24` runs; `n_60s_matched = 1,327`, `21` runs) and `> 45°` (`n_10s = 1,006`, `19` runs; `n_60s_matched = 1,142`, `19` runs). Neither stratum showed a listener effect: inside `15°–45°`, `T1 = −0.0458` (`p = 0.179`), `T2 = −0.0006` (`p = 0.973`), `T3 = −0.0053` (`p = 0.696`), `T4 = +0.12%` (`p_1 = 0.266`); beyond `45°`, `T1 = +0.0155` (`p = 0.496`), `T2 = +0.0075` (`p = 0.671`), `T3 = −0.0131` (`p = 0.369`), `T4 = +0.01%` (`p_1 = 0.491`).
2. **Realized bin density vs blinded skeleton:** Inside `[min_second, max_second]` track spans, `92.5%` (`3,899 / 4,216`) of 60-second bins met `>= 10` regular intervals, yielding `2,826` scored 60 s rows (`75%` of the blinded `3,788` skeleton). At 10 seconds, `56.5%` (`18,639 / 32,990`) of bins met `>= 5` regular intervals; requiring five active 10 s bins across both tracks simultaneously plus `>= 15°` separation reduced the `21,184` full-span skeleton to `2,089` scored 10 s rows (`SE(T1) = 0.01762`).

## What this rules out, what stays open, and next decisive test

- **Limits of the estimates.** The nominal 98.75% upper endpoints in [score.txt](../../experiments/pacific-pace-follow/score.txt) are +0.624% for T4, +0.01319 for T3 and +0.03732 for T1. T4 deletes each run's held-out errors while keeping the other predictions fixed. Those predictions can depend on the deleted run through training. A full deletion jackknife would refit the remaining folds. The T1 endpoint is on the observed scale. The [simulation](../../experiments/pacific-pace-follow/power.txt) starts with 21,184 candidate 10-second rows, while the empirical test scores 2,089. Converting the endpoint to a bound on latent coupling would require an attenuation model validated on the selected sample.
- **Timing of the comparison.** The [plan](../../experiments/pacific-pace-follow/plan.md) allows hour-mates from 10 to 180 minutes before or after the focal stretch. The cutoff check covers the focal pair features. A later control is available only retrospectively.
- **Matched sample check.** T4 uses 2,469 of 2,826 rows. Removing 357 rows from 2,011 distinct target moments leaves at least 1,654 moments, above the planned minimum of 200 even though the code counts moments before matching.
- **What stays open (explicit limits):**
  1. Smaller 10-second following slopes (`+0.01` to `+0.03`, including Hawaii T-1171's `+0.014`–`+0.027`) sit inside `T1`'s uncertainty interval because real 10 s bin coverage was `56.5%`.
  2. Single-site seafloor box arrays measure bearing without range, so pairs `>= 15°` apart may be kilometres apart; close-range (`< 500 m`) interactions, pairs `< 15°` apart, and the `5–10%` most crowded files omitted from `gate/` prior to `refill.py` are not tested here.
  3. Upstream 10-minute track formation and `what == "kept"` labels in `gate/` used finished 600-second blocks (`together.py`), track IDs are local to a 10-minute stretch, and acoustic reception at whale B is unmeasured.
  4. This study tests hunting-click pace only; it says nothing about social codas, buzz responses, or turning behavior.
- **Next decisive test:** Multi-animal synchronized archival tags (or wide-baseline 3D range-resolved arrays) where whale-to-whale distance (`< 500 m`), received level, and individual identity are known independently of click pace, evaluated with a strictly causal pre-cutoff forecast against both own prior behavior and same-hour non-simultaneous controls.

## Credits and replay

- **Source data:** Ocean Networks Canada Society ([S-ONC-BOX](../../SOURCES.md#s-onc-box-ocean-networks-canada-box-arrays), all 16 NEPTUNE hydrophone DOIs under CC BY 4.0); click extraction and `gate/` tables by `@abarsegov` ([T-4259](../../discoveries/shared-course-pacific.md), `#4259`). No raw audio or source rows are redistributed.
- **Replay:** See [`experiments/pacific-pace-follow/README.md`](../../experiments/pacific-pace-follow/README.md) (`python3 -I experiments/pacific-pace-follow/check.py` runs offline with Python standard library only).
