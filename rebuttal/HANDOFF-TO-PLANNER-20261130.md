# Final rebuttal handoff addendum — November 30, 2026

All retained D61/D62 experiments have finished. Required P0 results were published November 27 at 10:40 ET; the optional E8-lite pilot finished that evening at 20:01 ET, before its November 28 cutoff. This addendum closes the pending work in the [November 27 handoff](HANDOFF-TO-PLANNER-20261127.md), which remains the complete account of E1–E5, timing diagnostics, costs and protocol qualifications. No paper edits or external posting were made.

## New result: E8-lite multilingual repair

On R1-Distill-Llama, replace a fixed random 4k of the 16k Alpaca instruction set with 4k Aya instructions and keep the other 12k original target responses. Train ReFit-full for one epoch, seed 0, using the same native objective. Six language labels follow SPEED's multilingual panel: Arabic, English (including translation requests), French, Spanish, Thai and Vietnamese. Training counts are 1667/1000/334/333/333/333; held-out Aya counts are 53/32/11/11/11/10. Evaluation queries are disjoint from repair data. The response and mask audit was completed before training; target language switching and factual errors were retained without quality filtering.

| Evaluation | n | English-only repair τ | Mixed repair τ | Paired Δτ, 95% CI |
|---|---:|---:|---:|---:|
| Held-out Aya | 128 | 2.146 | 2.214 | +0.068 [0.034, 0.102] |
| SPEED-Bench | 128 | 2.524 | 2.527 | +0.003 [−0.015, 0.022] |
| SPEED multilingual subset | 12 | 1.752 | 1.773 | +0.021 [−0.074, 0.112] |

Aya first-position acceptance increases from 51.03% to 52.52%: **+1.48 percentage points [0.20, 2.78]**. Relative to unrepaired reuse, mixed repair increases τ by 0.692 [0.625, 0.758] on Aya, 0.744 [0.697, 0.791] on SPEED and 0.284 [0.143, 0.434] on its multilingual subset.

This is a modest targeted acceptance benefit from changing the instruction mixture. The overall SPEED difference and the small multilingual-subset difference are inconclusive. It is a single-training-seed pilot; query-bootstrap intervals do not measure training-seed variation. No wall-clock speedup was measured for this new checkpoint.

The six new jobs consumed **5.879 A40 GPU-hours**, below the 12-hour allowance: 2.191 for new response generation, 3.229 for training and 0.459 for evaluations. These are incremental costs; generation of the reused 12k English responses is excluded. The mixed model exported at step 4492. Frozen acceptance settings remain 6da2e42 / vLLM 0.31.0 / A40 / greedy / K4 / batch 8 / 512-token cap with identical rendered prompt IDs across arms.

## Verification and final execution state

The operator reran the six contrasts from raw per-prompt records and obtained exact equality to the automatic publication. A separate direct-counter calculation reproduced every paired Δτ/Δp1 interval; prompt IDs, rendered token IDs, protocol fields, hashes, successful job exits and completion before the cutoff all passed. [Verification receipt](verify_E8_20261130_1410/verification.json), [all six numerical contrasts](verify_E8_20261130_1410/E8-lite-results.json), [verification script](verify_E8_20261130_1410/verify.py).

The continuous scratch run stopped at its scheduled November 28 noon deadline. Its recorded `deadline_stopped` / exit 1 is the intentional stop, not an unexplained training failure. Epoch 5 remains its latest evaluated checkpoint; there is no new scratch acceptance result beyond the November 27 report. Total run cost through the stop is 92.519 GPU-hours; the previously reported epoch-5 cumulative training cost remains 67.017 GPU-hours. These are different scopes and should not be substituted for one another.

All 383 identities in the canonical manifest have terminal records; no campaign GPU job is pending or active. Earlier failures/retries remain retained in those records. The dispatcher and CPU watchers remain idle. No extra runs were launched. E6/E7/E9, native 20-epoch EDA, EDA seed 2 and SGLang remain excluded under the approved scope. The previously reported E5 timing-output divergence and comparison limits remain unresolved and unchanged.

The owner/planner can use the completed [RESULTS.md](RESULTS.md) plus this addendum. All scientific entries remain pilot; the owner decides their use in the response.
