# MASTER: NAACL 2027 sprint — derivative atlas + FollowSpec

Single source of truth for the sprint. Plan, research context, task specs,
runbooks, progress tracking and decisions all live here. If anything elsewhere
disagrees with this file, this file wins; flag the conflict in your journal.

Deadline: **ARR submission, Monday October 12, 2026, 11:59 pm AoE**
(= Tuesday October 13, 7:59 am Eastern). Internal target: submit by
**8 pm Eastern on Monday October 12**. All times below are Eastern (ET).

---

## 0. How to use this document

### 0.1 Who reads what

| Reader | Read every session | Read when relevant |
| --- | --- | --- |
| Owner (human) | §1 Status, §4 Task board, §13 Decision log, latest `reports/` | Everything else |
| Codex (builder) | `AGENTS.md`, §1, §2, §4, the spec of the task you claim in §7 | §5 research context, §6 experiments, §9 verification |
| Claude Code (operator) | `AGENTS.md`, §1–§4, §8 runbook, `notes/OPERATOR.md` | §6, §9, §10, §11 |

### 0.2 Files in the repo root

| Path | Purpose | Who writes |
| --- | --- | --- |
| `MASTER.md` | This plan and the live task board | Owner; agents edit only their task rows, §1 (operator) and §13 (operator records owner decisions) |
| `AGENTS.md` (and `CLAUDE.md` → symlink) | Standing rules for every agent | Owner |
| `notes/<TASK-ID>.md` | Append-only journal per task | The agent working that task |
| `notes/OPERATOR.md` | Claude Code's running state: jobs, queue, open incidents | Claude Code |
| `reports/YYYY-MM-DD.md` | Daily report for the owner, ready by 7:00 am ET | Claude Code |
| `reports/GATE-<n>.md` | Gate evidence reports | Claude Code |
| `$WS/artifacts/<run_id>/` | Every run's config, per-prompt records, results (per site; never in git) | The job itself |
| `sites/` (`README.md`, `heck.env`, `ice.env`) | Repository protocol, per-site paths and launchers (heck-srv, ICE) | Operator; owner fills `ice.env` |
| Ledger (`docs/research/experiments/`, `03_ALL_EXPERIMENTS.md`) | Formal record, `EXP-ATL-NNN` entries | Claude Code drafts; owner promotes |

### 0.3 Update rules (progress tracking)

1. **Claim before you work.** Set your task's row in §4 to `in progress`, put
   your agent name (`codex-1`, `claude-ops`, …) and an ET timestamp.
2. **Journal as you go.** Append to `notes/<TASK-ID>.md` at least every hour
   and at every meaningful event: what you tried, what happened, decisions,
   commands, file paths, test results. Never rewrite past entries.
3. **Finish visibly.** When acceptance tests pass, set the row to `review`
   with an evidence link (journal anchor, test output, artifact path). The
   operator re-runs the tests and sets `done`.
4. **Blocked is a status.** Set `blocked`, say on what in the row, and write
   the details in your journal. Then claim another ready task.
5. **Edit only your own rows.** Pull and rebase before editing `MASTER.md`;
   commit small changes with messages like `board: B2 review`.
6. **End every session with a handoff entry** in your journal: state, next
   step, open questions, so a fresh session can resume without you.

### 0.4 Kickoff prompts

**Codex (start as many parallel sessions as the plan allows):**

> Read AGENTS.md, then MASTER.md sections 0–4. Pick the highest-priority task
> in §4 whose Agent is `codex`, Status is `todo`, and dependencies are `done`.
> Claim it in §4, read its spec in §7, and keep a journal in
> notes/<TASK-ID>.md as described in §0.3. Build until every acceptance test
> passes, merge to main, set the row to `review` with evidence, then claim the
> next ready Codex task. Keep going until no Codex task is ready; then write a
> handoff entry in your journal and stop.

**Claude Code (one operator session at a time):**

> You are the sprint operator. Read AGENTS.md, then all of MASTER.md, then
> notes/OPERATOR.md and the latest reports/. Follow the operator loop in §8:
> keep §1 and §4 current, verify tasks in `review` by re-running their
> acceptance tests, launch jobs whose dependencies are met, monitor them,
> triage failures by the runbook, draft ledger entries, and write the daily
> report by 7:00 am ET and gate reports when due. Record your state in
> notes/OPERATOR.md before every pause so the next operator session can
> resume. Never change evaluation code after the protocol freeze without an
> owner decision in §13.

---

## 1. Status at a glance

*Operator updates this section at least three times a day.*

| Field | Value |
| --- | --- |
| Last updated | 2026-11-30T14:05:22.364341-05:00 (codex-1 builder/operator) |
| Sprint day | ARR rebuttal phase; P0 targetNov27, finalNov28 EOD ET |
| Next gate | Retained D61/D62 work complete, including optional E8; owner/planner can use verified results and final Nov30 handoff. |
| Paper framing | **Official pivot D-45:** family drafters (EAGLE-3/DFlash) on post-trained derivatives. Distillation/off-lineage post-training breaks them (−14…−30% per-token); on-policy RL largely does not; a dedicated drafter recovers ×1.65 τ. Method: cheap training-set-free repair (interface `fc` re-fit) vs oracle; triage; economics. [plan](reports/PAPER-PLAN-v3.md) |
| Experiment pause marker | **Lifted 17:32 ET** by codex-1 on owner authorization (§13 D-12) |
| Jobs running | No active or pending campaign GPU jobs. Canonical queue1202986 and CPU watchers idle; scratch stopped at Nov28 noon deadline. |
| Blockers | No execution blocker. Previously reported fresh-process timing-output divergence remains unresolved. |
| Owner action needed | None for completed scope. Optional E8 used5.879/12GPUh; owner decides use of pilot results. |

---

## 2. Mission and roles

### 2.1 Mission

Submit a strong ARR long paper by October 12. Run two tracks in parallel:

- **Atlas track:** measure how frozen state-of-the-art drafters (EAGLE-3,
  DFlash) lose acceptance on dozens of real public derivatives (fine-tunes,
  adapters, merges, quantized variants) of Llama-3.1-8B-Instruct and Qwen3-8B,
  separating target shift from workload shift.
- **Method track:** train one drafter against a distribution of derivatives
  (FollowSpec) and test zero-shot transfer to held-out derivatives against
  matched controls.

Gate 3 (Thursday) picks the framing: a **method paper** if FollowSpec beats
all controls on held-out derivatives, otherwise an **atlas paper**. Both share
data and opening sections, so nothing is wasted.

Be ambitious: compute is plentiful (40 A40s, 4 dedicated H200s, a shared
cluster of hundreds of H100s/H200s). The binding constraints are serial
dependencies and correctness, not GPUs.

### 2.2 Roles

| Role | Does | Never does |
| --- | --- | --- |
| **Owner** (human) | Lifts the pause; makes every research decision and gate call; writes and approves paper text; promotes ledger entries; submits | — |
| **Codex** (builder) | Writes code and tests; downloads models and datasets; builds pipelines, training code, analysis scripts, LaTeX tables; fixes bugs filed as FIX tasks | Launches large sweeps or training jobs; changes gates, predictions or framing; edits evaluation code after the freeze without a §13 decision |
| **Claude Code** (operator) | Verifies Codex's acceptance tests; launches and monitors jobs; triages crashes; makes small operational fixes; analyzes outputs; drafts ledger entries; maintains §1, §4 and `notes/OPERATOR.md`; writes daily and gate reports; regenerates figures; helps draft paper text when asked | Rewrites core logic (files a FIX task for Codex instead); makes research decisions; interprets beyond what the numbers show |

**Owner operational authorization (2026-10-06, direct):** Codex also owns
necessary integration, publication, recovery and launch/monitoring of approved
method jobs. It continues through stages as their prerequisite checks pass,
without waiting for another user prompt or a calendar gate date. This overrides
the builder-only job restriction in the role table. Coordinate task/queue
ownership in journals, avoid duplicate submissions, and preserve the existing
research decisions, gate criteria, data checks and pause contract.

**Owner operator takeover (2026-10-07, direct):** codex-1 is builder AND operator; claude-ops stopped. T1 uses heck-srv1/3, I1 uses heck-srv4 and heck-srv2:0–3. Inspect `pgrep -af "[q]ueue.py"` and the target stage before every launch. No new D-39/M5 or I2 jobs.

**Handoffs between agents** happen only through §4 and the journals: the
operator files `FIX-n` rows assigned to `codex` with a link to the failing
run; Codex claims them like any task. Codex works on branches
`codex/<TASK-ID>` and merges to main only after its tests pass. The operator
runs jobs from main only, on a tagged commit recorded in each run's config.

---

## 3. Timeline (Mon Oct 5 – Mon Oct 12)

| Day | Date | Codex (build) | Claude Code (operate) | Owner | Gate / exit |
| --- | --- | --- | --- | --- | --- |
| 1 | Mon Oct 5 | B1 pools, B2 harness, B3 mixtures, B4 workloads, B6 training scaffold, W1 LaTeX skeleton | O1 orchestration and monitoring; env lock; download monitoring; run Gate 1 smoke cells as B2 lands | Lift pause; ARR registration; cluster booking; confirm cutoffs (D-04) | **Gate 1 (engine)** by 11 pm |
| 2 | Tue Oct 6 | B5 data generation, B6 complete, B7 eval driver, B8 covariates | Golden cells and noise floor; launch atlas EAGLE-3 sweeps (A4); launch bank data generation (M2) once B5 verified | Freeze pools and splits; record predictions before sweeps (D-05) | Sweeps and data generation running |
| 3 | Wed Oct 7 | B9 transport, B10 DFlash and Qwen3 paths, B11 EAGLE 3.1 pipeline, B12 figure scripts | **Protocol freeze 9 am**; Gate 2 checks; launch M3 training (12 runs); DFlash sweeps (A7); covariates (A6) | Review Gate 2 | **Gate 2 (verification)** by noon |
| 4 | Thu Oct 8 | B13 number checker; FIX tasks | Held-out evaluation M4; Gate 3 report by 6 pm; launch P1 runs (M5–M7); transport subset (A8) | **Gate 3 decision**; start shared paper sections | **Gate 3 (framing)** by 8 pm |
| 5 | Fri Oct 9 | LaTeX tables, appendix tables; FIX tasks | P1 evaluation; wall-clock timing on dedicated H200s (A9); figures v1; ledger drafts | Write results sections | All P0 results final |
| 6 | Sat Oct 10 | Lints; FIX tasks only | **Hard freeze 12:00**: bug reruns only; regenerate all figures from ledger | Complete draft | **Gate 4 (freeze)** |
| 7 | Sun Oct 11 | Format and anonymity lint | Number checker over the draft; final figures | Self-review against §11.5; anonymize; appendix; checklist | Submission-ready PDF |
| 8 | Mon Oct 12 | — | Final checks | Final read; **submit by 8 pm** | Submission ID |

### 3.1 Gates

- **Gate 1 — engine (Mon 11 pm).** Pass if the pinned vLLM runs EAGLE-3 with
  LoRA targets, DFlash, and EAGLE-v1 on the Llama base, and repeat runs agree.
  Fail fallback: EAGLE-3 on the known-good 0.17.1 harness for main tables;
  DFlash on its own engine in separate tables; never mixed.
- **Gate 2 — verification (Wed noon).** Pass if every check in §9 passes for
  every pipeline feeding P0 results. A failure blocks only the affected jobs.
- **Gate 3 — framing (Thu 8 pm).** Method framing if FollowSpec's median
  per-derivative gain over each of the three comparison arms (data-matched
  parent-only, text-matched parent-labeled, multi-version distillation) has a
  bootstrap 95% interval excluding zero on the held-out Llama pool, and parent
  retention passes TOST at a 2% margin. Otherwise atlas framing; redirect P1
  compute to atlas DFlash, transport and Qwen3 cells.
- **Gate 4 — freeze (Sat noon).** No new experiments; reruns only for bugs.
  If only P0 atlas results are solid, consider a 4-page short paper.

### 3.2 Heck-only operation — owner decisions D-19, D-41

**Update 2026-10-07 (D-41): ICE is unreliable and treated as down for the rest of the sprint.** Both D-40 tracks (Track T, Track I)
run on heck A40s; see D-41 for the proposed GPU split. The ICE kit (`ops/ice/`, O2) stays in the repo for later.

Original D-19 text: The ICE cluster is down until Thursday October 8. Until then **every job runs on heck** (§8.2 placement is overridden;
`sites/README.md`). Everything runs on A40s, so both tracks stay on one GPU type, which keeps comparisons clean (never
mix GPU types). The dedicated H200s (heck-srv6) stay A9-only unless the owner reallocates them; they are occupied by
another user as of Oct 5.

**Priority order on the A40s (method critical path first, atlas in parallel):**
1. **Method data path, in the background as early as possible.** B5 on A40s: Magpie training prompts for every accepted
   bank adapter (500 each) and on-policy child responses with vLLM multi-LoRA (§5.4 settings). Response generation is
   cheap: an 8B model at batch ≫ 1 on one A40. It can start for all A2-accepted bank-candidate adapters plus the base
   before D-04 is final; the cutoff only drops children, and generated data is reusable. Mixture children follow once
   the B3 validation rule is decided.
2. **Feature capture online, not offline.** Paired child + base EAGLE-3 tap features take ~48 KB per token (3 taps ×
   4096 × bf16 × 2 passes), ≈1.5 TB per arm at 30M tokens and ≈6 TB for four arms; `/home/heck2` has ~2 TB free. Bank
   children are LoRAs of the base, so one weight copy serves both passes by toggling the adapter; this fits an A40
   (16 GB weights + drafter + activations). B5/B6 should train with online capture (B5 step 3).
3. **M3 training on A40s** (4 arms × 3 seeds, one A40 each), once B5/B6 pass and D-04/D-05/D-06 are decided; then M4 on
   A40s. Budget estimates go in the journals before launch.
4. **Atlas track in parallel on the remaining A40s:** A2 freeze → A3 → A4/A7 sweeps; A5 when its child set is chosen.
5. **Default A40 split** (operator adjusts by queue state): heck-srv2 + heck-srv3 for the method track; heck-srv5,
   heck-srv1:6–7 and any freed GPUs for the atlas. Other users hold heck-srv1:0–5 and heck-srv4.

Gate 3 (Thu) stands. If M3/M4 cannot finish in time on A40s, the §3.1 rule applies to whatever exists; the owner decides.

---

## 4. Task board (live)

Status values: `todo` · `in progress` · `blocked` · `review` · `done` ·
`dropped`. Priority: P0 must ship, P1 should ship, P2 only after Gate 3.

| ID | Task | Pri | Agent | Depends on | Due | Status | Claimed by / updated | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| B1 | Derivative pool curation, both bases | P0 | codex | — | Mon | done | codex-1 / 2026-10-05T22:42:51-04:00 | [journal](notes/B1.md); finaldraft_retry acceptance both bases;18 tests; 200 sampled + all64 bank adapters staged; full cosine matrices; merged556e955; operator re-run PASS (23 tests, both validators, independent checks) with A2 notes ([B1 journal](notes/B1.md)) |
| B2 | Atlas cell harness on pinned vLLM | P0 | codex | — | Mon | done | codex-1 / 2026-10-05T17:50:31-04:00 | [journal](notes/B2.md); [six-cell acceptance](artifacts/B2_acceptance_20261005/acceptance_report.json); merged 8651954; 14 tests pass; operator re-run PASS with notes ([B2 journal](notes/B2.md)) |
| B3 | LoRA-mixture builder | P0 | codex | — | Mon | done | codex-1 / 2026-10-06T01:40:25-04:00 | [journal](notes/B3.md); [D-20 PASS](artifacts/B3_D20_acceptance_20261006/results.json);12 tests, all7×16 fp32 max9.11e-5, native vLLM pass; merged0dd7d15; original bf16 failure preserved; operator re-run PASS under D-20 (16 tests; checker; fp32 max 9.11e-5 recomputed) ([B3 journal](notes/B3.md)) |
| B4 | Workload builder (SPEED-Bench + Magpie prompts) | P0 | codex | — | Mon | done | codex-1 / 2026-10-05T22:34:14-04:00 | [journal](notes/B4.md); [smoke acceptance](artifacts/B4_smoke_20261005/acceptance.json); 11 tests, five derivatives × two splits, zero leakage; merged 592c919; A3 production pending; operator re-run PASS (11 tests; leakage 0) with A3 flags ([B4 journal](notes/B4.md)) |
| B5 | On-policy data generation + feature capture pipeline | P0 | codex | B3, B4 | Tue | done | codex-1 / 2026-10-06T02:17:25-04:00 | [journal](notes/B5.md); [bounded acceptance](artifacts/B5_acceptance_20261006/acceptance.json);96 tests, bank4-arm and mixture3-arm GPU checks, native sampler pass; merged16fca41; full production corpora belong to M1/M2; operator re-run PASS (96 tests; native trim check reproduced) ([B5 journal](notes/B5.md)) |
| B6 | FollowSpec trainer: arms, losses, configs (EAGLE-3) | P0 | codex | — | Tue | done | codex-1 / 2026-10-06T04:28:23-04:00 | [journal](notes/B6.md); [rank96 capacity/export PASS](artifacts/B6_mixture_offload_20261006/acceptance.json);104 tests,peak28.70GiB; mergedfce4967; use both explicit memory flags; operator re-run PASS (134 tests; rank-96 capacity reproduced; M3 flags --release-grad-before-forward --offload-saved-tensors) |
| B7 | Held-out evaluation driver + Gate 3 report generator | P0 | codex | B2 | Tue | done | codex-1 / 2026-10-05T22:38:52-04:00 | [journal](notes/B7.md); [synthetic acceptance](artifacts/B7_acceptance_20261005/acceptance.json); 9 tests, 94% coverage across200 trials; merged ec802a4; operator re-run PASS (9 tests; coverage 0.967, noisy-twice 0.953) ([B7 journal](notes/B7.md)) |
| B8 | Covariates pipeline | P0 | codex | B1 | Tue | done | codex-1 / 2026-10-05T23:34:01-04:00 | [journal](notes/B8.md); [acceptance](artifacts/B8_acceptance_final_20261005/acceptance.json);22 CPU tests; native dense/LoRA/AWQ/CT/GPTQ checks pass; code1ab1661 merged; FIX-2 token-input integration before production; operator re-run PASS (tests; consolidated check; self KL 0, child 0.383) |
| B9 | Transport-cell scorer | P1 | codex | B2 | Wed | blocked | codex-1 / 2026-10-06T01:30:25-04:00 | [journal](notes/B9.md); [validation FAIL](artifacts/B9_speed_validation_20261006/results.json); n10 SPEED: rho0.505<0.8, sign30%<90%; branch8e917f8 retained, no merge |
| B10 | DFlash and Qwen3 training paths | P1 | codex | B5, B6 | Wed | review | codex-1 / 2026-10-06T05:03:11-04:00 | [journal](notes/B10.md); [B6(a–g) PASS both paths](artifacts/B10_acceptance_20261006/acceptance.json);155 tests; DFlash H200/Qwen A40 overfit, both A40 exports; merged9a9e1d7; operator recheck pending |
| B11 | EAGLE 3.1 baseline training pipeline | P1 | codex | — | Wed | blocked | codex-1 / 2026-10-05T17:50:31-04:00 | [journal](notes/B11.md); recipe/license gaps remain; pause lifted; 8 checker tests pass |
| B12 | Analysis and figure scripts | P0 | codex | B7 | Wed | done | codex-1 / 2026-10-05T22:50:05-04:00 | [journal](notes/B12.md); [acceptance](artifacts/B12_acceptance_20261005/acceptance.json); 6 tests,18 exhibit families byte-identical twice; merged054561a; operator re-run PASS (8 tests; 86 files byte-identical; cross-session identical except code_commit) ([B12 journal](notes/B12.md)) |
| B13 | Number-to-ledger checker for the draft | P0 | codex | B12 | Thu | done | codex-1 / 2026-10-05T23:28:03-04:00 | [journal](notes/B13.md); [acceptance](artifacts/B13_acceptance_20261005/acceptance.json);12 combined tests; actual-ledger valid bundle passes and altered macro caught; code9173385 merged; operator re-run PASS (14 tests; 3 tamper cases caught) ([B13 journal](notes/B13.md)) |
| W1 | ACL/ARR LaTeX skeleton, both framings | P0 | codex | — | Mon | done | codex-1 / 2026-10-05T17:08:24-04:00 | [acceptance](notes/W1.md); both latexmk builds pass (2/1 pages); operator re-run PASS ([W1 journal](notes/W1.md)) |
| O1 | Orchestration, monitoring, env lock | P0 | claude-ops | — | Mon | done | claude-ops / 2026-10-05T16:43-04:00 | [journal](notes/O1.md); `ops/` (status.sh, launch.py, 8 tests pass); lock = atlas/env/requirements.lock |
| O2 | ICE site preparation: exact env locks, Slurm launch/submit, model stager, heck→ICE sync, engine validation runbook | P0 | claude-ops | O1 | Wed | blocked | claude-ops / 2026-10-07T15:07-04:00 | [runbook](ops/ice/README.md); [journal](notes/O2.md); ops tests 41 pass; done when ICE validate_compare runs on ICE; blocked: ICE unavailable (D-41); kit kept for later |
| A1 | Gate 1 smoke cells + timing | P0 | claude-ops | B2 | Mon | done | claude-ops / 2026-10-05T17:54-04:00 | [journal](notes/A1.md); [GATE-1](reports/GATE-1.md); ledger EXP-ATL-001/002; 71 cells validated |
| A2 | Freeze pools and splits (manifests) | P0 | claude-ops | B1 | Tue | done | claude-ops / 2026-10-05T22:45-04:00 | [journal](notes/A2.md); [proposal](reports/A2-proposal.md); manifests atlas/pools/ (sha256 Llama ecd8814b1340…, Qwen3 25f19d6c7355…) |
| A3 | Build workloads for every pool derivative | P0 | claude-ops | B4, A2 | Tue | done | claude-ops / 2026-10-06T01:36-04:00 | [journal](notes/A3.md); rendered workloads artifacts/A3_rendered_20261006 (index.json own-domain 163; index_speed128.json general 174); audit overlap 0 |
| A4 | Atlas EAGLE-3 sweep, both bases, K = 2/4/8 | P0 | claude-ops | A1, A3 | Wed | done | claude-ops / 2026-10-06T23:08-04:00 | [journal](notes/A4.md); 1,038/1,059 cells ok; 21 zero-step cells await FIX-6 rerun; census complete: 87/87 per base at K 2/4/8 after FIX-6 retries; [EXP-ATL-005](ledger/EXP-ATL-005.md) |
| A5 | Ledger children re-measured (dose-response) | P0 | claude-ops | A1 | Tue | todo | | |
| A6 | Covariates for every derivative | P0 | claude-ops | B8, A2 | Wed | in progress | claude-ops / 2026-10-06T12:15-04:00 | [journal](notes/A6.md); capture + covariates chain running |
| A7 | Atlas DFlash sweep, both bases | P0 | claude-ops | A1, A3 | Wed | done | claude-ops / 2026-10-06T23:08-04:00 | [journal](notes/A7.md); sweep complete; zero-step cells await FIX-6; census complete: native K 87/87 per base + K4 subset 10/10; [EXP-ATL-005](ledger/EXP-ATL-005.md) |
| A8 | Transport decomposition, ~20 derivatives | P1 | claude-ops | B9 | Thu | todo | | |
| A9 | Wall-clock speedups, dedicated H200s | P1 | claude-ops | A4 | Fri | todo | | |
| M1 | Bank manifest + sampled mixtures | P0 | claude-ops | A2, B3 | Tue | done | claude-ops / 2026-10-06T14:23-04:00 | [journal](notes/M1.md); fresh D-33 plan: 30 bank + **30 admitted mixtures** (round 1 29/30 after 34 collision retries; round 2 fills to 30; 60/60 filters results, 0 failures); `artifacts/M1_D28_20261006/admission2` (ready) |
| M2 | Bank data generation (all arms’ data) | P0 | codex / claude-ops | B5, M1 | Tue | done | claude-ops / 2026-10-06T23:08-04:00 | D-36 approved; [finalized data PASS](artifacts/M2_D28_20261006/finalized_D36/results.json), no blockers; [Gate 2 method verification](reports/GATE-2-method-20261006.md); operator verified 2026-10-06T23:08: assembly batch_audit passed (1,294 steps × 12, 10,320,835 tokens/arm), 20/20 decoded masks valid, finalized_D36 under D-36 |
| M3 | Train four arms × 3 seeds (Llama, EAGLE-3) | P0 | codex / claude-ops | B6, M2 | Wed | in progress | codex-1 / 2026-10-07T19:27:30.385759-04:00 | All4 full-budget seed0 arms sealed1294steps/10320835tokens; all3 D39lambda variants sealed250steps/1991138tokens. Native validation continuing; held-out evaluation in M4. [journal](notes/M3.md) |
| M4 | Held-out evaluation + Gate 3 report | P0 | codex / claude-ops | B7, M3, A4 | Thu | review | codex-1 / 2026-10-07T23:48:19-04:00 | [full report](reports/M4-full-seed0-20261007.md); [independent raw audit](artifacts/M4_independent_20261007_2347/results.json); 1010/1010 cells; EXP-ATL-012; n50 plus degraded tails15/9 |
| M5 | Ablations: λ = 0, bank only, s_max = 1, λ sweep | P1 | codex / claude-ops | M3 | Fri | in progress | codex-1 / 2026-10-07T22:23:00.121795-04:00 | Approvedlambda0/.03/.1/.3 public+stressK4 andall-armstressK8 reportscomplete/verified [EXP-ATL-010](ledger/EXP-ATL-010.md); otherablationsnotstarted; noGate3certification |
| M6 | FollowSpec on DFlash and on Qwen3-8B | P1 | claude-ops | B10 | Fri | todo | | |
| M7 | EAGLE 3.1 baseline, then FollowSpec on it | P1 | claude-ops | B11 | Fri | todo | | |
| M8 | Delta-KD objective; online adaptation curves | P2 | claude-ops | Gate 3 | Fri | todo | | |
| G1–G4 | Gate reports (`reports/GATE-n.md`) | P0 | claude-ops | see §3.1 | §3 | in progress | claude-ops / 2026-10-05T18:32-04:00 | G1: [reports/GATE-1.md](reports/GATE-1.md) (18:32, revised 22:11) → **PASS** (D-08) |
| R1 | Daily reports (`reports/YYYY-MM-DD.md`) | P0 | claude-ops | — | daily 7 am | todo | | |

*Add `FIX-n` rows below as needed (Agent `codex`, Depends on the failing run).*

| ID | Task | Pri | Agent | Depends on | Due | Status | Claimed by / updated | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| FIX-1 | A2 filter script: vLLM loadability + coherence per derivative (no B task covers it; spec in notes/FIX-1.md) | P0 | codex | B1, B2 | Tue am | done | codex-1 / 2026-10-05T22:41:55-04:00 | [journal](notes/FIX-1.md); [acceptance](artifacts/FIX-1_acceptance_20261005/acceptance.json); approved50% criterion, base/child/broken pass;19 tests; merged880e68e; operator re-run PASS (48 tests) ([FIX-1 journal](notes/FIX-1.md)) |
| FIX-2 | Exact rendered token input and explicit matched LoRA setting in B2 | P0 | codex | B2, B4 | now | done | codex-1 / 2026-10-05T23:51:05-04:00 | [journal](notes/FIX-2.md); [acceptance](artifacts/FIX-2_rendered_retry_20261005/acceptance.json);34 tests + paired5-prompt GPU checks pass; code898f0c7 merged; operator re-run PASS (71 tests; checker; single BOS 10/10) ([FIX-2 journal](notes/FIX-2.md)) |
| FIX-3 | A40 production path for B4/B5 (D-19): allow full Magpie and response generation on A40s (currently H100/H200-only for production, notes/BUILD-AUDIT item 8) and implement online paired feature capture for B5/B6 training (§3.2 storage estimate) | P0 | codex | B4, B6 | Tue am | done | codex-1 / 2026-10-06T00:15:17-04:00 | [journal](notes/FIX-3.md); [acceptance](artifacts/FIX-3_online_final_20261006/check/results.json);29 tests, paired5-response GPU runs, exact fresh/zero online checks; merged8b70bc2; full B5/B6 integration next; operator re-run PASS (tests; independent native online check identical) ([FIX-3 journal](notes/FIX-3.md)) |
| FIX-4 | M1/M2 production assembler implementing D-27: mixture candidate sampling + filter-run jobs + admission, per-child prompt/general assignment, response-generation job lists (child, base, PO-D, parent share), paired trimming, four arm manifests, batch audit; emits launcher-ready job files (operator launches) | P0 | codex | B5, B6, A2 | Tue am | review | codex-1 / 2026-10-06T17:28:53-04:00 | [journal](notes/FIX-4.md); M2 integration published; new M3 matched-job planner/H200 D26 opt-in:195 tests PASS; [tests](artifacts/FIX7_integration_20261006/M3_integration_tests.log); M2 execution continues in M2 row |
| FIX-5 | generate_magpie: (a) oversample in rounds until the target count or 5× the candidate budget (D-23), then fall back cleanly (write a shortfall result, exit 0/known code); (b) always shut the vLLM engine down on error (hung engines held 13 GPUs for up to 75 min). Qwen3 derivatives yield 5–58/64 valid queries per default budget (incl. official Qwen/Qwen3-8B-AWQ 50/64) | P0 | codex | B4 | Tue am | done | codex-1 / 2026-10-06T04:37:10-04:00 | [journal](notes/FIX-5.md); merged9fe87da,119 tests + GPU cleanup; [9 bank retry jobs](artifacts/FIX5_bank_prompt_retry_jobs_20261006/jobs.jsonl),18 dry runs PASS; tagged main2994c24,operator launches; operator re-run PASS (21 recovery/workload tests); retries launched |
| FIX-6 | run_cell: per D-32, do not abort a cell on zero-step requests; write them to per_prompt with counters and `zero_step: true`, exclude from macro AL, and report `n_zero_step`; tests first; must merge **before Wed 9 am protocol freeze**. 6 A4 cells failed on this (A4 journal) | P0 | codex | B2 | Tue | done | claude-ops / 2026-10-06T16:18-04:00 | [journal](notes/FIX-6.md); [final acceptance PASS](artifacts/FIX6_final_acceptance_20261006/acceptance.json);266 tests covered,29 follow-up pass;1435 legacy cells exact; mergedfe87b43;34 fresh A4/A7/A6 retry jobs with launcher dry runs PASS; operator retries pending; operator re-run 2026-10-06T16:18: 264 CPU pass (+1 env-only), pinned env 3/3, legacy audit 1,435 unchanged; 34 retries running (`ops/waves/FIX6_retry.sh`) |
| FIX-7 | followspec.production responses: per D-35 accept a Magpie `shortfall` run (training split, provenance/pins otherwise identical, exhausted D-23 budget) when its valid count ≥ the target's D-27 own-Magpie need (per-FS-target count / 2; 250 for 30 bank + 30 mixtures); record each shortfall target and count in assignment/results; all other targets still need 500; tests first | P0 | codex | M2 prompts | Tue | done | claude-ops / 2026-10-06T17:45-04:00 | [journal](notes/FIX-7.md); [CPU acceptance](artifacts/FIX7_acceptance_20261006/acceptance.json);269 CPU +1 native pass (expected system vLLM pin failure),27 new tests;121 response jobs/61 render commands; published b4b5f86/run-FIX7-20261006; integration660f703 on GitHub; pinned-engine2 + shortfall27 independent rechecks PASS; operator re-run 2026-10-06T17:45 in run-FIX7-20261006 (b4b5f86): 291 CPU pass (+1 env-only), pinned 3/3; diff reviewed vs D-35; real plan: shortfalls r1-03 364/250, r1-06 388/250 recorded |
| FIX-8 | atlas.covariates loader gaps (A6, 16 derivatives): FP8 'unvalidated quantized backend: fp8' (4 Qwen3), 'modelopt' (3), 'auto-round' (1); Llama FP8 `hf_quantizer` AttributeError (3); missing `quant_method` (1, atmanhealth); NVFP4 nonfinite logits (1); safetensors shards named `pytorch_model-*.safetensors` without index (SmileyLlama, AstaBrief); support where the pinned engine's effective weights are reproducible, else fail explicitly as now; tests first | P2 | codex | B8 | Wed | ready | claude-ops / 2026-10-06T17:01-04:00 | after M2/M3 work; else Limitations exclusion; [journal](notes/A6.md) |

| FIX-9 | M3-to-M4 immutable job handoff: verify trained exports, preserve exact rendered tokens and paired LoRA controls, K4 all arms plus FS/Frozen K2/8; tests first | P0 | codex | B7, B6 | Tue | review | codex-1 / 2026-10-06T18:02:37-04:00 | [journal](notes/FIX-9.md); incremental M3→M4 job handoff with immutable predecessor indexes, matched controls, A40 placement;219 tests PASS including partial→full and B7 roundtrip; [tests](artifacts/FIX7_integration_20261006/M4_overlap_final_tests.log) |

| FIX-10 | Immutable M2 response retries preserving successful sources and exact generation controls | P0 | codex | M2 | Tue | review | codex-1 / 2026-10-06T17:53:40-04:00 | [journal](notes/FIX-10.md); immutable response retry + shared dispatcher owner lock;211 tests PASS; actual parent retry preflights PASS; [tests](artifacts/FIX7_integration_20261006/recovery_lock_final_tests.log); M2 queue continues |

| FIX-11 | Parallelize the long M2 parent generation with unchanged global per-prompt seeds/batch boundaries and immutable shard join | P0 | codex | M2 | Tue | review | codex-1 / 2026-10-06T18:27:50.039037-04:00 | [journal](notes/FIX-11.md);225 CPU tests and native64-query join/pairing PASS; sampled bitwise replay not established even unsharded; [evidence](artifacts/FIX11_repeat_20261006/acceptance.json) |

| FIX-12 | Explicit deterministic native-batch subdivision option for exact matched tokens/steps; default unchanged, adoption owner-gated | P0 | codex | M2 | now | done | claude-ops / 2026-10-06T19:24-04:00 | [journal](notes/FIX-12.md);235 tests + actual12-run native/runtime replay PASS;10320835tokens/1294steps,15splits;20sample masks reviewed; [acceptance](artifacts/FIX12_acceptance_20261006/acceptance.json); owner adoption pending; operator re-run 2026-10-06T19:24: 338 pass (+1 env-only) at a3492fa; adopted by D-36 |

| FIX-13 | D-37 explicit single-seed M3→M4 feasibility handoff, reuse existing Frozen controls, retain full default validation | P0 | codex | FIX-9 | now | done | claude-ops / 2026-10-07T07:05-04:00 | [journal](notes/FIX-13.md);243 full tests+23 targeted pass; actual single-seed stage reuses202primary references, zero newjobs; merged301a6a6/c7c69cc; operator re-run 2026-10-07T07:05: 346 CPU pass (+1 env-only) at run-FIX13 (301a6a6); c7c69cc budget guard present in main and FIX15 tag |

| FIX-14 | D-38 sealed reduced-budget four-arm data and single-seed training jobs with unique run identities | P0 | codex | M2, FIX-13 | now | done | claude-ops / 2026-10-07T02:03-04:00 | [journal](notes/FIX-14.md);252 tests + actual matched native audit +8 dry runs PASS; [preflight](artifacts/M3_pilot_D38_20261007/preflight.json); merged0502703; operator re-run 2026-10-07T02:03: 379 CPU pass (+1 env-only) at 6da2e42; pilot batch_audit 250 steps × 12 / 1,991,138 tokens |
| FIX-15 | D-38 checkpoint-ready pilot evaluation, Frozen reference reuse, unique evaluation identities and automatic handoff | P0 | codex | FIX-14 | now | done | claude-ops / 2026-10-07T02:03-04:00 | [journal](notes/FIX-15.md);276 tests + actual immutable export and real Frozen reuse PASS; merged6da2e42; automatic pilot watcher/queue active; operator re-run 2026-10-07T02:03: 379 CPU pass (+1 env-only); panel.json fixed 01:24:58 before pilot launch 01:32 (10 targets, hash-selected) |
| FIX-16 | Operational retry overlays and continuous full-budget M4 handoff using frozen evaluation code | P0 | codex | FIX-15 | now | done | claude-ops / 2026-10-07T13:46-04:00 | [journal](notes/FIX-16.md);288 tests, actual collision plans and controller dry-run PASS; mergedbd19324; frozen evaluation6da2e42 unchanged; canonical queue/controller live; operator re-run 2026-10-07T13:46: 391 CPU pass (+1 env-only) at bd19324; atlas/ and followspec/ identical to frozen 6da2e42 (empty diff) |

| FIX-17 | D-39 matched short lambda ablation: explicit opt-in, sealed data reuse, unique jobs and automatic frozen-harness evaluation | P0 | codex | FIX-14, FIX-15 | now | done | claude-ops / 2026-10-07T14:42-04:00 | [journal](notes/FIX-17.md);303 CPU tests +6 actual dry runs + frozen-controller reference check PASS; merged79a13ed; [preflight](artifacts/M5_D39_20261007/preflight/results.json); operator re-run 2026-10-07T14:42: 415 CPU pass (+1 env-only) at 387bdd3 (contains 79a13ed) |
| FIX-18 | D-39 controlled target-update stress panel: provenance, disjoint discovery/confirmation, quality and Frozen screening | P0 | codex | B2, B4, FIX-17 | now | done | claude-ops / 2026-10-07T14:42-04:00 | [journal](notes/FIX-18.md);312 CPU tests, actual360 weight comparisons/43478 prompt audit,32 sandbox reference checks,152 dry runs PASS; [panel](artifacts/D39_stress_20261007/panel/audit.json); [preflight](artifacts/D39_stress_20261007/prepared/preflight/results.json); operator re-run 2026-10-07T14:42: 415 CPU pass (+1 env-only); evaluation files identical to frozen 6da2e42; panel = 6 local code/math SFT adapters (steps 50/100/200), none in bank; 0 prompt overlap with 43,478 training hashes |
| FIX-19 | ICE relocation for sealed followspec/atlas stages: (a) verified path-prefix remap (heck WS → ICE WS) when reading sealed manifests/stages, re-checking every file hash, never rewriting originals; (b) site-aware job placement instead of hard-coded `heck-srv*` (`followspec/evaluation_jobs.py`, `response_shards.py`, `pilot_watch.py`, `ops/method_recovery.py` dry-run node); (c) planners emit `--node slurm --gpus slurm` jobs when SITE=ice; tests first; no evaluation-metric change (protocol frozen) | P1 | codex | O2 | Thu | blocked | codex-1 / 2026-10-07T19:35:57.070005-04:00 | [journal](notes/FIX-19.md); mergedc741792;325 tests,75 actual copied files/20decoded masks PASS; [8 native/Slurm dry runs](artifacts/FIX19_acceptance_20261007/native_preflight/results.json); no ICE jobs submitted; site config and engine validation pending; parked: ICE unavailable (D-41) |

| FIX-20 | Serialize shared lambda inference export planning; restart failed public-panel controller without altering frozen evaluation | P0 | codex | FIX-17, FIX-18 | now | review | codex-1 / 2026-10-07T19:27:30.385759-04:00 | [journal](notes/FIX-20.md); merged633b4a0,317 tests +12 actual exports verified; [audit](artifacts/FIX20_recovery_20261007/export_audit.json); repaired3269112 passed76 dry runs and queued38 public lambda0 cells |

| FIX-21 | D-39 K8 stress follow-up: all four trained arms plus Frozen, all approved lambda values, same fixed development panel and frozen harness | P1 | codex | FIX-17, FIX-18 | now | review | codex-1 / 2026-10-07T19:43:05.071350-04:00 | [journal](notes/FIX-21.md); mergede39c8cb;330 tests +224 actual dry runs PASS; [preflight](artifacts/D39_K8_20261007/preflight/results.json);112K8 jobs dispatched, watcher3298174 reports4lambda variants automatically |
| T1 | Track T phase 1: stage + evaluate public lineage/reasoning/RL checkpoints (H1–H3) with EAGLE-3 K4 and DFlash native K, general workload; per-position acceptance | P0 | claude-ops / codex | A4, A7 | Thu noon | review | codex-1 / 2026-10-08T02:03:46-04:00 | [journal](notes/T1.md); phase1 64cells + [phase1b](reports/T1-phase1b-20261008.md);EXP-ATL-011/015; owner framing pending |
| T3 | Track T C1 (exploratory): domain vs model shift: teacher-forced EAGLE-3 agreement vs derivative and vs Instruct on R1-Distill/Nemotron traces; Qwen3 thinking vs non-thinking cells | P0 | codex | T1 | Thu 12:00 | review | codex-1 / 2026-10-08T02:03:46-04:00 | [journal](notes/T3.md); 7tests;8HF conditions,n8;4thinking cells,n128;[report](reports/T1-phase1b-20261008.md);EXP-ATL-015 |
| T4 | Track T C2 (exploratory): dedicated-drafter oracle `yuhuili/EAGLE3-DeepSeek-R1-Distill-LLaMA-8B` on T1 prompts (EAGLE-3 K4) | P0 | codex | T1 | Thu 12:00 | review | codex-1 / 2026-10-08T02:03:46-04:00 | [journal](notes/T4.md); dedicated R1 drafter p1 .411→.705,tau1.730→2.848,n128;[report](reports/T1-phase1b-20261008.md);EXP-ATL-015 |
| T5 | Track T C3 (exploratory): on-policy RL vs distillation vs KL: more RL checkpoints (step ladders, arch-compatible), Tülu ladder, child‖base KL for all T1 models, retention-vs-KL plot with the atlas | P0 | codex | T1, A6 | Thu 12:00 | blocked | codex-1 / 2026-10-08T02:03:46-04:00 | [journal](notes/T5.md);17KL diagnostics +TMLR paired cells and atlas plot complete; longer Llama ladder blocked: empty repos/missing licenses;[report](reports/T1-phase1b-20261008.md);EXP-ATL-015 |
| FIX-23 | Correct historical census p1 summary to apply D-32 paired zero-step exclusion; preserve pooled-step vs prompt-macro provenance and all legacy artifacts; reanalyze 348 pairs | P0 | codex | FIX-6, P1 | now | review | codex-1 / 2026-10-08T16:47:21.871205-04:00 | [journal](notes/FIX-23.md);11tests+348actualpairsPASS;[audit](reports/P1-census-pairing-audit-20261008.md);14D32p1corrections;frozenmetrics/generationcompatibility;EXP023 |
| P1 | Pivot: population expansion: (a) label 174 atlas + T1 derivatives by post-training type from cards, retention by type × drafter; (b) add 6–10 distilled/reasoning + 2–3 on-policy RL derivatives per base (compatible, licensed), SPEED-128 + MATH-500 subset | P0 | codex | T1 | Thu pm | review | codex-1 / 2026-10-08T16:58:59.175590-04:00 | [journal](notes/P1.md);[typedreport](reports/P1-typed-population-20261008.md);201cards/66frozenpairs;[historical174 audit](reports/P1-census-pairing-audit-20261008.md);FIX23 corrects14pair exclusions;EXP021/023 |
| P2 | Pivot (P0 per D-46): mechanism: fixed-prefix 2×2 crossover (taps parent/derivative × verifier parent/derivative) on parent/derivative/public texts; per-layer tap swaps; top-1 disagreement + margin; top-1 OOV bound; targets R1-Distill-Llama, Nemotron-Nano, R1-0528-Qwen3, Tülu-3 DPO, one GRPO control; Nemotron reasoning on/off cells | P0 | codex | T3 | Fri | review | codex-1 / 2026-10-08T15:48:50.558182-04:00 | [journal](notes/P2.md);HF15/15 andNemo4/4complete;[HFreport](reports/P2-crossover-20261008.md);[toggle complete](reports/P2-nemotron-toggle-20261008.md);studyfigures saved |
| P3 | Pivot: repair (EAGLE-3) per D-46 matrix: calibration / fc-only / fc-LoRA / decoder-LoRA / fc+decoder-LoRA / full warm-start / scratch once; ckpts 50/150/300; 3 seeds on winner; R1-Distill first (oracle), then top-2 on Nemotron + R1-0528-Qwen3 + 1 RL negative control; recovery vs oracle; GPU-hours incl. data gen | P0 | codex | T4 | Thu 12:00 | in progress | codex-1 / 2026-10-10T00:20:48.854355-04:00 | D51officialprimary andD52MATH500/timing integrated [report](reports/P3-primary-official-20261010.md); only64kproduction finalexports/scalingintegration pending. |
| P4 | Pivot: DFlash repair (B10 path; DFlash also exposes `fc`) on the two Llama targets | P1 | codex | P3, B10 | Fri | review | codex-1 / 2026-10-08T15:54:44.534927-04:00 | [journal](notes/P4.md); [completed24-cell report](reports/P4-DFlash-repair-20261008.md);fc/fullpositivebothLlamatargets;pairedCIs/nulls/lengths/costs;EXP019 |
| P5 | Pivot: triage probe validated on census + P1 (AUROC for retention < 0.9; cost vs a direct short measurement) | P1 | codex | P1 | Sat | in progress | codex-1 / 2026-10-08T17:02:55.003260-04:00 | [journal](notes/P5.md); [SPEED+prefixcurve](reports/P5-triage-pilot-20261008.md);[174censustriage](reports/P5-census-triage-20261008.md);historicalprovenanceexplicit;pairedquery/checkpointCI;prospectivecost/transfervalidationopen |
| P6 | Pivot: economics: A40 wall-clock for reused vs repaired vs dedicated; repair GPU-hours vs dedicated-drafter training cost | P1 | codex | P3 | Sat | review | codex-1 / 2026-10-10T00:20:48.854355-04:00 | D52officialtiming66/66 rawverified with pairedCIs, cold/warm/costtables. [primaryreport](reports/P3-primary-official-20261010.md);3LaTeXtablescompile,8analysistestsPASS. |
| E1 | D50 / P3: Official EAGLE-3 drafter reuse/4k repair; conditional16k | P0 | codex | D50 | Fri18ET | review | codex-1 / 2026-10-10T00:20:48.854355-04:00 | Officialprimary confirmed by D51three-seed repair deltas; all16k andD52coverage complete. [primaryreport](reports/P3-primary-official-20261010.md); productionrobustness retained. |
| E2 | D50 / P3: Training-free n-gram and suffix opt-in baselines | P0 | codex | D50 | Fri18ET | review | codex-1 / 2026-10-09T15:15:31.013283-04:00 | [consolidated raw report](reports/P3-D50-consolidated-20261009.md); ngram16/16 full cells complete and raw-recomputed. Suffix unavailable in pinned env; null/unavailable outcome retained, no env modification. Tests/smokes pass. |
| E3 | D50 / P3: Independent Llama1B draft_model K4/K6 | P0 | codex | D50 | Fri18ET | review | codex-1 / 2026-10-09T15:15:31.013283-04:00 | [consolidated raw report](reports/P3-D50-consolidated-20261009.md);8/8 K4/K6 acceptance cells complete; [independent timing](reports/P6-independent1B-timing-20261009.md) b1/b8 both complete,3process×3warm, paired CIs. |
| E4 | D50 / P3: Matched generic16k scratch full drafter | P0 | codex | D50 | Fri18ET | review | codex-1 / 2026-10-09T15:15:31.013283-04:00 | [consolidated raw report](reports/P3-D50-consolidated-20261009.md); generic16k scratch training complete4477steps,8/8 export evaluations raw-verified; paired scratch-vs-warm negative result retained. |
| E5 | D50 / P3: Second epoch and TTT4 vs3 gap-closing controls | P0 | codex | D50 | Fri18ET | in progress | codex-1 / 2026-10-10T00:20:48.854355-04:00 | E5a/b complete; 64kproduction stillhealthy: E5c-generic64k-fc 16612/18448 (90.0%); E5c-generic64k-full 13936/18448 (75.5%). Automaticfrozenexports/finalMATH500;350GBfloor; noofficial64k perD52. |
| E6 | D50 / P6: 16k timing and validated speedup cost model | P0 | codex | D50 | Fri18ET | done | codex-1 / 2026-10-09T02:53:08.585653-04:00 | [complete16k timing](reports/P6-generic16k-timing-20261009.md); [cost validation](reports/P6-D50-cost-model-20261009.md); all30timing cells and independent audits complete, fit tests8pass; [journal](notes/P6.md), EXP020.; operator re-ran 8 tests + held-out check 03:20 ([OPERATOR](notes/OPERATOR.md)) |
| E7 | D50 / P3: Nemotron generic16k fc/full repair | P0 | codex | D50 | Fri18ET | review | codex-1 / 2026-10-09T15:15:31.013283-04:00 | [consolidated Nemotron table](reports/P3-D50-consolidated-20261009.md); production generic16k fc/full complete2625steps,16/16 export evaluations raw-verified. Optional timing extension tracked P6; corrected official initialization tracked E1. |
| T2 | Track T phase 2 (only if T1 finds no robust mode): controlled heavy-training sweep on heck A40s (LoRA/high-rank or A40-feasible full FT, increasing steps; D-41) | P1 | codex | T1 | Fri | todo | | [plan](reports/TRACK-T-plan.md) H4 |
| I1 | Track I: independent-drafter census on heck A40s (D-41) (Llama-3.2-1B-Instruct → Llama-3.1-8B-Instruct derivatives; Qwen3-0.6B/1.7B → Qwen3-8B derivatives), `draft_model` in frozen harness (vLLM 0.31.0 supports it) | P0 | codex | — | Thu | review | codex-1 / 2026-10-08T03:17:45.597459-04:00 | [complete report](reports/I1-census-complete-20261008.md);180/180cells;90pairs;all60targets;[journal](notes/I1.md);EXP-ATL-013 |
| I2 | Track I: zero-data / scalable repair methods (from owner's external brainstorm + brief §5) | P0 | owner / codex | I1 | Fri | superseded | | [brief](reports/TRACK-I-independent-drafters-problem.md); superseded by I3–I5 (D-43 plan) |
| I3 | Track I Q2 (exploratory): small zero-data per-child drafter KD pilot (Magpie → child greedy responses → LoRA KD of 1B drafter → merged export) on a handful of degraded pre-cutoff children; controls D0/D_B/D_pool | P0 | codex | I1 | Thu ~22:00 checkpoint | review | codex-1 / 2026-10-08T01:59:20-04:00 | [journal](notes/I3.md); [complete pilot](reports/I3-pilot-complete-20261008.md);44/44pairs,n64;23exports;own LoRA gains,transfer mostly null;EXP-ATL-014 |
| I4 | Track I Q3 (exploratory): cross-evaluate ~8 donor repairs on other degraded children + cached greedy-agreement probe as a ranking signal | P0 | codex | I3 | Fri ~12:00 checkpoint | review | codex-1 / 2026-10-08T01:59:20-04:00 | [journal](notes/I4.md); [complete pilot](reports/I3-pilot-complete-20261008.md);44/44pairs,n64;23exports;own LoRA gains,transfer mostly null;EXP-ATL-014 |
| I5 | Track I Q4 (exploratory, capped): head-only KD vs LoRA KD on ~4 children | P2 | codex | I3 | Fri | review | codex-1 / 2026-10-08T01:59:20-04:00 | [journal](notes/I5.md); [complete pilot](reports/I3-pilot-complete-20261008.md);44/44pairs,n64;23exports;own LoRA gains,transfer mostly null;EXP-ATL-014 |

| FIX-22 | Remove optional launcher PID-file visibility wait from serial dispatch; distinguish actual queue processes from diagnostic shells | P0 | codex | T1, I1 | now | review | codex-1 / 2026-10-08T00:26:07-04:00 | [journal](notes/FIX-22.md);66 tests PASS; merged b262763; sole queue3531265 restarted preserving active jobs |
| FIX-24 | E1 official-drafter repair trains on a random embedding: `followspec.family_repair` loads EAGLE-3 via `SpeculatorModel.from_pretrained` without `load_verifier_weights()`; the official yuhuili release omits `embed_tokens`, so the trainer's frozen embedding is random while vLLM uses the target embedding. Fix the official path; prove production path unchanged; rerun E1 official 4k fc/full (both targets) in new dirs; mark existing official-repair cells invalid (retain) | P0 | codex | E1 | now | review | codex-1 / 2026-10-10T00:20:48.854355-04:00 | Core CPU/GPU parity and allcorrected4k/16kreruns complete; official3seedresults confirmed. [journal](notes/FIX-24.md); operator22tests. Oldinvalidcells excluded; collisionretry verified. |

| W2 | Independent complete NAACL paper draft in paper/codex, supplied ACL template, TikZ figures, verified citations and numeric provenance | P0 | codex | D52 | now | review | codex-1 / 2026-10-10T00:53:59-04:00 | [PDF](paper/codex/main.pdf), [Overleaf ZIP](paper/codex/codex-overleaf.zip), [validation](paper/codex/validation.json), [journal](notes/W2.md); complete independent 14-page draft, four TikZ figures, 22 citations; raw-checked pilot results |

| W3 | Synthesize Codex and Claude paper drafts into paper/codex-final; compare narrative, figures and evidence; compile complete ACL draft | P0 | codex | W2 | now | review | codex-1 / 2026-10-10T01:14:12-04:00 | [PDF](paper/codex-final/main.pdf), [Overleaf ZIP](paper/codex-final/codex-final-overleaf.zip), [synthesis choices](paper/codex-final/SYNTHESIS.md), [validation](paper/codex-final/validation.json), [journal](notes/W3.md); 14 pages, main content within 8, four TikZ figures, standalone rebuild PASS |

| REV1 | Strengthen ReFit evidence: long/sampled reasoning, capacity and parent-supervision controls; separate Markdown, Claude manuscript untouched | P0 | codex | D53 | now | review | codex-1 / 2026-10-10T02:31:15.670216-04:00 | [completed evidence report](reports/REV1-paper-strengthening-20261010.md), [journal](notes/REV1.md), [pilot ledger](ledger/EXP-ATL-026.md); all42 evaluations +7 trainings complete;7 matched audits and26 regression tests PASS; raw-recomputed CIs, nulls retained |

| REV2-P0 | D54 E8/E14/E12/E9/E10 and CPU A1–A10; separate results report, Claude draft untouched | P0 | codex | D54 | Sat20:00 | review | codex-1 / 2026-10-10T17:07:38.526246-04:00 | [results](reports/REV2-results-20261010.md), [completion evidence](artifacts/REV2_live_analysis_20261010_1255/progress-20261010_170738_526266.json); all mandatory runs successful and independently reduced; pilot, no owner promotion |
| REV2-P1 | D54 E11/E17/E13/E16; separate results report, Claude draft untouched | P1 | codex | D54 | Sun08:00 | review | codex-1 / 2026-10-10T20:33:02.312031-04:00 | [results](reports/REV2-results-20261010.md), [completion evidence](artifacts/REV2_live_analysis_20261010_1255/progress-20261010_203302_312192.json); all mandatory runs successful and independently reduced; pilot, no owner promotion |
| REV2-P2 | D54 E15/E18 and optional sampled timing; separate results report, Claude draft untouched | P2 | codex | D54 | Sun12:00 | review | codex-1 / 2026-10-10T13:43:34.228374-04:00 | [results](reports/REV2-results-20261010.md), [completion evidence](artifacts/REV2_live_analysis_20261010_1255/progress-20261010_134334_228395.json); all mandatory runs successful and independently reduced; pilot, no owner promotion |
| REV3-X5 | D55 DFlash16k repairs,3R1seeds, frozen panels and precision timing | P0 | codex | D55,B10 | Sun08:00 | review | codex-1 / 2026-10-10T17:01:42.289542-04:00 | [results](reports/REV3-results-20261010.md); [86-job completion evidence](artifacts/REV3_X5_live_analysis_20261010_1420/20261010_170126_526250/progress.json); independently reduced, pilot |
| REV4-P0 | D56 Y1 EAGLE b1 n128 timing, Y2 DFlash MATH-500 timing, Y3a Nemotron thinking-on eval | P0 | codex | D56 | Sun14:00 | review | codex-1 / 2026-10-11T09:16:59.004195-04:00 | [results](reports/REV4-results-20261011.md); [all141jobs and raw analyses](artifacts/REV4_P0_live_20261011_0322/20261011_091644_963445/progress.json); pilot |
| REV4-P1 | D56 Y3b thinking-on repair, Y4 DFlash Qwen family, Y5 DFlash Nemotron seeds1-2, Y6 official 0.5k/64k, Y7 parent-supervision 16k, Y8 linear alignment, Y9 census stats | P1 | codex | D56 | Mon02:00 | review | codex-1 / 2026-10-12T13:32:17.767098-04:00 | [results](reports/REV4-results-20261011.md); [all110jobs exit0, raw proof](artifacts/REV4_status_20261012_1335/P1-proof.json);40acceptance+19timing contrasts; allrequiredY3b–Y9 complete; pilot |
| REV4-P2 | D56 Y10 math-domain long-budget repair data | P2 | codex | D56,REV4-P1 dispatched | Mon10:00 | blocked | codex-1 / 2026-10-12T13:32:17.767098-04:00 | Y10all16responsejobs failed (12length-filter query shortfall,4engine-memory startup); no completed data/training; ~351GBdisk; [diagnosis/Handoff](notes/REV4.md) |
| REV4-R1 | D56 rerun Y1 Nemotron reuse MATH-500 (first 128) b1 timing: 3 fresh processes x 3 warm passes, same exports/renders/harness; also rerun the paired `none` arm in the same wave. Reason: process r2 of REV4-Y1-t1-reuse-math128-b1 ran at 0.84x vs 1.31x/1.31x (cold pass normal); keep the original attempt | P0 | codex | REV4-P0 | Sun22:00 | review | claude-ops / 2026-10-12T05:00-04:00 | 1.296x [1.218,1.383]; [analysis](artifacts/OPS_REV4R1_rerun_20261012_0046/analysis_20261012_0500/results.json); [journal](notes/REV4-ops.md) |
| REV5 | Three-hour review evidence: drift, amortization, longer-data paired analysis and experiment ETA | P0 | codex | owner chat 2026-10-12 | Mon17:13ET | review | codex-1 / 2026-10-12T14:25:36.476122-04:00 | [report](reports/REV5-three-hour-evidence-20261012.md); [journal](notes/REV5.md); tests4pass, code a3ebdaa; GPU extension separately blocked |
| REV5-LONG | Supplementary first128 MATH500,8192-cap acceptance on existing official repairs | P0 | codex | seven frozen cells complete | Mon17:13ET target | review | codex-1 / 2026-10-12T15:53:01.246016-04:00 | [results](reports/REV5-long128-results-20261012.md); independent paired raw reduction; pilot |
| REV5-COMP | Audit competing-method feasibility and elapsed estimates (EDA prioritized) | P0 | codex | owner query2026-10-12 | immediate | review | codex-1 / 2026-10-12T16:03:24.580288-04:00 | [audit](reports/REV5-competitor-feasibility-20261012.md); primary-source/repository inspection, no new jobs |
| REV5-EDA | In-depth EDA paper/code comparison and manuscript-ready differentiation memo | P0 | codex | owner request | immediate | review | codex-1 / 2026-10-12T16:13:06.386247-04:00 | [report](reports/REV5-EDA-comparison-20261012.md); full paper + pinned code audit, CPU algebra check; paper untouched |
| CLEANUP-1 | Post-submission disk reclamation: manifest deletions and regeneration recipes; preserve paper and raw evidence | P0 | codex | owner 2026-10-23 authorization | now | in progress | codex-1 / 2026-10-23T14:31:32.049673-04:00 | [journal](notes/CLEANUP-1.md); [deletion report](reports/CLEANUP-20261023.md) |
| REBUTTAL | D61/D62 P0 comparisons, timing diagnostics and scratch/cost checks | P0 | codex | D-61 / D-62 | Nov27 noon ET | review | codex-1 / 2026-11-27T16:41:44.803925-05:00 | Complete10:40ET; operator raw rerun exactmatch,78tests. [results](rebuttal/RESULTS.md); [completion](rebuttal/verify_P0_20261127_1640/completion.json). |
| REBUTTAL-E8 | Conditional multilingual mixed16k repair and paired evaluation | P1 | codex | REBUTTAL / D-61 | Nov28 EOD ET | review | codex-1 / 2026-11-30T14:05:22.364341-05:00 | Finished Nov27 20:01; all six contrasts independently verified,5.879/12GPUh. [evidence](rebuttal/verify_E8_20261130_1410/verification.json); [handoff](rebuttal/HANDOFF-TO-PLANNER-20261130.md). |
| REBUTTAL-HANDOFF | Updated self-contained return to rebuttal planning agent | P0 | codex | REBUTTAL | now | review | codex-1 / 2026-11-30T14:05:22.364341-05:00 | [Nov30 final addendum](rebuttal/HANDOFF-TO-PLANNER-20261130.md) closes E8/scratch status; [Nov27 full handoff](rebuttal/HANDOFF-TO-PLANNER-20261127.md). |

---

## 5. Research context (what agents need to know)

### 5.1 The paper

| | Method framing | Atlas framing |
| --- | --- | --- |
| Working title | FollowSpec: One Speculative Drafter for Every Fine-Tune of Its Base Model | When Does a Speculative Drafter Survive Its Target's Fine-Tuning? An Atlas of Public Derivatives |
| Chosen when | Gate 3 passes | Gate 3 fails or is inconclusive |
| Lead claim | A drafter trained once against many derivatives transfers to unseen ones, beyond controls that match its data | How much, when and why frozen drafters lose acceptance on real derivatives |

Research questions: (1) How much acceptance do frozen drafters lose on real
derivatives once target shift is separated from workload shift? (2) How does
the loss depend on speculation depth and drafter architecture? (3) Which
measurable derivative properties predict it? (4) How much of a derivative's
change does a frozen drafter inherit through its input features? (5) Can a
drafter trained against many derivatives transfer to unseen ones?

### 5.2 Definitions

- **Derivative**: any model built from a base: LoRA adapter, full fine-tune,
  merge, quantized variant, abliterated or RL-tuned model.
- **A00**: base target + frozen drafter, on the derivative's workload.
  **A10**: derivative target + frozen drafter, same workload.
  **A01 / A11**: base / derivative target with a trained drafter.
- **Target shift** = A10 − A00 (workload held fixed). **Workload shift** =
  A(base; derivative's workload) − A(base; general workload).
- **Retention** = A10 / A00.
- **Acceptance length**: macro mean accepted tokens per verification step,
  including the bonus token. Greedy decoding throughout.
- **K**: speculative tokens per step (chain drafting for EAGLE family).
- **Transport**: what a frozen drafter inherits by receiving the derivative's
  hidden states instead of the base's (see §6, A8).

### 5.3 Theory used in the paper

- **Proposition 1 (depth amplification).** With per-token acceptance b and K
  drafted tokens, E[L] = (1 − b^(K+1)) / (1 − b). The relative sensitivity
  ∂ ln E[L] / ∂b = 1/(1−b) − (K+1) b^K / (1 − b^(K+1)) rises monotonically with
  K. Example: b from 0.80 to 0.75 costs 9% of accepted length at K = 4 and 18%
  at K = 15. Prediction: relative loss from a derivative grows with K.
- **Proposition 2 (tracking bound).** Under speculative sampling, per-position
  acceptance is b(p, q) = Σ min(p, q) = 1 − TV(p, q). With Δp = p_child − p_base
  and Δq = q(h_child) − q(h_base) on the same prefix:
  ½‖Δp − Δq‖₁ − (1 − b_base) ≤ 1 − b_child ≤ (1 − b_base) + ½‖Δp − Δq‖₁.
  The tracking error ‖Δp − Δq‖ governs derivative acceptance when the base fit
  is good; FollowSpec's delta term targets it.

### 5.4 FollowSpec (the method)

A training recipe applied to a released drafter. Architecture and inference
are unchanged; the output is a drop-in checkpoint.

**Component 1, derivative-distribution training.** Train against many
targets: real bank children (pre-cutoff public LoRA adapters) plus sampled
LoRA mixtures:

    Δ_sampled = s · Σ_{i∈S} w_i · c_i · B_i A_i ,   w ~ Dirichlet(α),  s ~ U[0, s_max]

represented exactly as one adapter: B = [s w_1 c_1 B_1, …], A = [A_1; …],
rank Σ r_i (c_i = alpha_i / r_i, or alpha_i / sqrt(r_i) with rsLoRA). Data per
child: Magpie prompts generated by the child plus shared general prompts;
responses generated on-policy by the child; white-box targets from the child.
A share of steps uses the base model itself.

**Component 2, delta-consistency objective.** On identical token sequences,
with child and base target passes and drafter passes on child features h_c and
base features h_0:

    d(v)  = [log q(v|h_c) − stopgrad(log q(v|h_0))] − [log p_c(v) − log p_0(v)]
    d̄     = Σ_{v∈V_k} p_c(v) · d(v)
    L     = D(p_c ‖ q(h_c)) + β · D(p_0 ‖ q(h_0)) + λ · Σ_{v∈V_k} p_c(v) · (d(v) − d̄)²

D is the drafter's native training loss (EAGLE-3 train-time-test loss; DFlash
block loss). V_k is the child target's top-k tokens inside the drafter's
vocabulary. The centered term is the squared log-space distance to the
Delta-KD target q* ∝ q(h_0) · p_c / p_0. Apply it at every draft position of
the drafter's native unroll.

**Starting hyperparameters** (owner may change via §13):

| Setting | Default |
| --- | --- |
| Initialization | RedHatAI/Llama-3.1-8B-Instruct-speculator.eagle3 |
| Bank | All filtered pre-cutoff LoRA adapters (target 30–60); ledger children excluded |
| Mixtures | 30 sampled; \|S\| ∈ {2, 3}; α = 0.5; s_max = 1.5; discard any mixture whose perplexity on the shared general set exceeds the worst real bank child's |
| Samples per child | 1,000 (50% the child's Magpie prompts, 50% shared general prompts) |
| Parent share | 25% of training samples, on the base's own data |
| Generation | Max 512 new tokens; temperature 0.6, top-p 0.95 unless the released drafter's recipe specifies otherwise (record which) |
| Token budget | Identical across arms (about 30M training tokens per arm; record the exact count) |
| Optimizer | AdamW, LR 2e-5, cosine, 3% warmup, 1 epoch, bf16, speculators' default batch size |
| Loss weights | β = 1.0; λ = 0.1 (P1 sweep {0.03, 0.1, 0.3}); k = 32 |
| Seeds | 3 per arm |

### 5.5 Training arms (what each isolates)

All arms start from the same checkpoint and match tokens, steps, optimizer
and seeds. They differ only as listed.

| Arm | Targets and data | Isolates |
| --- | --- | --- |
| **FS** (FollowSpec) | Bank + mixtures, child data, λ = 0.1 | The method |
| **MVD** (multi-version distillation) | Bank only (more samples per child to match tokens), λ = 0 | Contribution of mixtures + delta term |
| **PO-D** (data-matched parent-only) | Same prompts as FS; responses, features and labels from the base | Target diversity versus prompt diversity |
| **PO-T** (text-matched parent-labeled) | Same child-generated responses as FS; features and labels from the base | Target features and labels versus response text |
| Frozen | The released drafter, untrained | Reference cells A00, A10 |

FS and the delta term need base-target features and distributions on
child-generated sequences, so data generation captures both passes.

### 5.6 Checkpoints

| Role | Model ID |
| --- | --- |
| Primary target | meta-llama/Llama-3.1-8B-Instruct |
| EAGLE-3 drafter | RedHatAI/Llama-3.1-8B-Instruct-speculator.eagle3 |
| DFlash drafter | z-lab/LLaMA3.1-8B-Instruct-DFlash-UltraChat |
| EAGLE-v1 drafter (analysis only) | yuhuili/EAGLE-LLaMA3.1-Instruct-8B |
| Second target | Qwen/Qwen3-8B (non-thinking) |
| Qwen3 EAGLE-3 drafter | RedHatAI/Qwen3-8B-speculator.eagle3 |
| Qwen3 DFlash drafter | z-lab/Qwen3-8B-DFlash-b16 |

These match the ledger: EXP-MTH-021 used the same EAGLE-v1 and EAGLE-3,
EXP-MTH-022 the same DFlash. Pin every model to a revision hash.

### 5.7 Pools and splits

- **Pools.** At least 60 Llama and 40 Qwen3 derivatives after filtering,
  stratified across adapters, full fine-tunes, merges and quantized variants,
  plus abliterated and RL-tuned ones where available.
- **Cutoffs** (pending owner confirmation, §13 D-04): Llama bank = created
  before 2025-07-01; Qwen3 bank = created before 2026-01-01. Later uploads form
  the test pools, after removing any whose author also appears in the bank. A
  test pool must keep at least 30 derivatives; if not, propose a new cutoff.
- **Leakage.** A test derivative is excluded if its weight update has cosine
  similarity above 0.9 with any bank adapter; bank adapters above 0.95 with
  each other are deduplicated. Prompt sets for training and test are disjoint.
- **Ledger children** (the update library, about 50 Llama configs) are never
  in the bank; they are a controlled held-out set and the A5 dose-response.

### 5.8 Workloads

Every derivative is evaluated on (a) a fixed general set: 128 prompts from
SPEED-Bench's Qualitative split, and (b) its own domain: 64 Magpie prompts it
generates itself. Training prompts never overlap with either.

---

## 6. Experiment specs

### 6.1 Atlas track

| ID | What | Settings | Output | Success criterion |
| --- | --- | --- | --- | --- |
| A1 | Gate 1 smoke cells, timing, noise floor | EAGLE-3, EAGLE-v1, DFlash on the Llama base; 128 GSM8K prompts from EXP-MTH-021; K = 4; base A00 repeated 20 times | Engine lock, per-cell timings, noise floor | All drafters run; LoRA = merged within noise; known child's drift negative, near ledger's −0.248 |
| A2 | Freeze pools | Filters of B1 plus vLLM loadability and coherence (perplexity on the general set at most 2× base; no degenerate outputs on 10 prompts); deduplication; split | `pool_manifest_<base>.csv` with `pool` column, frozen and hashed | Counts meet §5.7 |
| A3 | Workloads per derivative | §5.8 | Prompt files, hashed | All derivatives covered |
| A4 | EAGLE-3 sweep | Both bases; every derivative; A00 and A10 at K = 2, 4, 8 on its own workload; base on the general set once per K | Atlas core table | Complete, no failed cells unexplained |
| A5 | Ledger children | Update-library configs; A00, A10 at K = 4 (K = 2, 8 for a subset) | Dose-response table | Matches ledger direction for documented children |
| A6 | Covariates | B8 on every derivative | Covariate table | Complete |
| A7 | DFlash sweep | Both bases; native block size, plus K = 4 if the engine allows | DFlash table | Complete or documented |
| A8 | Transport | B9 on ~20 derivatives spanning the loss range; validated against vLLM A00/A10 | Transport ratios | Offline cells track vLLM (see §9) |
| A9 | Wall-clock | 5 derivatives spanning the loss range; batch 1 and 8; target-only, frozen drafter, FS drafter; dedicated H200s only | Speedup table | Exclusive-GPU runs, 3 repeats each |

### 6.2 Method track

| ID | What | Settings | Output | Success criterion |
| --- | --- | --- | --- | --- |
| M1 | Bank and mixtures | Bank = pre-cutoff filtered adapters minus duplicates; 30 mixtures per §5.4 | `bank_manifest_llama.csv`, mixture adapters | Mixtures pass B3 tests and the perplexity filter |
| M2 | Data generation | B5 for every bank child, mixture and the base; both child and base passes on child sequences | Training shards per arm | §9 data-path checks pass |
| M3 | Train arms | FS, MVD, PO-D, PO-T × 3 seeds, §5.4 defaults | 12 checkpoints | Configs equal except intended fields; all load in vLLM |
| M4 | Held-out evaluation | Llama test pool + ledger children; A11 and A01 for all 12 checkpoints and frozen; K = 4 (K = 2, 8 for FS and frozen) | `reports/GATE-3.md` | Report complete; owner decides |
| M5 | Ablations | λ = 0 with mixtures; bank only with λ = 0.1; s_max = 1; λ ∈ {0.03, 0.3} | Component table | — |
| M6 | Generality | FS vs MVD vs PO-D on DFlash (Llama) and on EAGLE-3 (Qwen3) | Generality table | — |
| M7 | Strongest baseline | Train EAGLE 3.1 for Llama; then FS from it; evaluate as M4 | Baseline row | — |
| M8 | P2 extras | Delta-KD KL objective; online adaptation curves from frozen vs FS initialization | Appendix | Only after Gate 3 |

### 6.3 Predictions (owner records in §13 before A4 and M3 launch)

1. LoRA adapters keep median EAGLE-3 retention above 95% at K = 4; full
   fine-tunes keep less.
2. Relative loss grows with K at the rate Proposition 1 predicts.
3. DFlash loses more than EAGLE-3 in relative terms at its native block size.
4. Target KL and tap displacement predict loss better than weight-delta norm.
5. Mass outside the drafter vocabulary predicts EAGLE-3's loss on non-English
   derivatives, but not DFlash's.
6. FS beats PO-D on held-out derivatives, with most but not all of the gain
   already captured by MVD.
7. FS keeps parent acceptance within 2%.
8. FS's gains are largest where the frozen drafter lost most.

---

## 7. Build task specs (Codex)

Every spec has the same shape: goal, steps, outputs, acceptance tests, out of
scope. A task is done only when every acceptance test passes and the evidence
is in `notes/<TASK-ID>.md`. Put new code under `atlas/`, `followspec/` or
`paper/`; never change the default behavior of existing scripts.

### B1. Derivative pool curation (both bases)

**Goal.** Candidate lists and staged weights of public derivatives of
`meta-llama/Llama-3.1-8B-Instruct` and `Qwen/Qwen3-8B`.

**Steps.**
1. List derivatives through the Hub's base-model relations, per relation type:
   `base_model:adapter:<base>`, `base_model:finetune:<base>`,
   `base_model:merge:<base>`, `base_model:quantized:<base>`.
2. Record per candidate: `model_id`, `revision` (commit hash), `relation`,
   `created_at`, `author`, `license`, `downloads`, `gated`, file formats,
   `size_bytes`; for adapters `r`, `lora_alpha`, `use_rslora`, `target_modules`.
3. Tag `type`: lora_adapter, full_finetune, merge, quantized_fp8,
   quantized_awq, quantized_gptq, abliterated, rl_tuned (card mentions RL,
   GRPO, PPO or DPO), other.
4. Exclude gated without access, unknown or non-research licenses, GGUF-only,
   MLX-only, EXL2-only, other architectures, repos without weights.
5. Tokenizer check from tokenizer and config files only: `tokenizer_identical`
   (hash of `tokenizer.json` vs base) and `template_changed` (chat-template
   hash). Exclude non-identical tokenizers.
6. Stratified sample of about 100 candidates per base across types, preferring
   higher downloads within a stratum; keep the full list too.
7. Assign `pool` by the cutoffs in §5.7 and drop test candidates whose author
   is in the bank. Report counts per type and pool.
8. Download every sampled candidate's weights to shared storage with resume;
   log progress and total size. Adapters first, then quantized, then full
   fine-tunes.
9. For adapters, compute pairwise cosine similarity of flattened weight
   updates (BA per module, concatenated) and flag pairs above the §5.7
   thresholds.

**Outputs.** `atlas/curate_pool.py` + tests; `$WS/artifacts/atlas/candidates_<base>.csv`;
`$WS/artifacts/atlas/pool_draft_<base>.csv`; download log; similarity table.

**Acceptance tests.** Schema (every field, no duplicate IDs); counts sum
correctly; no author in both pools; 10 random rows per base listed with Hub
URLs in the journal for owner spot checks; download log shows every sampled
model present with matching revision.

**Out of scope.** Loadability and coherence filters (A2).

### B2. Atlas cell harness on a pinned vLLM

**Goal.** `atlas/run_cell.py`: measure one cell (target, drafter, K, prompt
set) on a newly pinned engine, for full-weight targets and base + LoRA.

**Steps.**
1. New environment with the latest stable vLLM, at least 0.22 if available
   (EAGLE 3.1 and DFlash), otherwise at least 0.20.1 (DFlash). Lock file
   committed. The 0.17.1 environment is untouched.
2. Inputs: target ID and revision, or base plus adapter path; drafter ID and
   method (`eagle3`, `eagle`, `dflash`); K; prompt file; seed; max new tokens
   (default 512); batch size.
3. Outputs per AGENTS.md rule 5: per-prompt accepted lengths and draft counts,
   per-position conditional acceptance, macro acceptance length including the
   bonus token, engine version, GPU type, wall-clock time.
4. Reuse metric definitions from `scripts/run_vllm_eval.py`; document any
   unavoidable difference.

**Acceptance tests.** On the Llama base with the 128 GSM8K prompts of
EXP-MTH-021, K = 4: (a) two repeats agree within the ledger's noise floor
(0.0138) or the difference is reported; (b) the narrow GSM8K LR 2e-4 child of
EXP-MTH-018 (adapter located via that entry's Artifacts) shows negative
A10 − A00 of similar size to −0.248; (c) the same child as LoRA and as merged
weights agree within the repeat difference; (d) EAGLE-v1 and DFlash each
produce valid cells; record DFlash's block size and K options; (e) per-cell
wall-clock time for each drafter. The 0.17.1 harness measured 3.0559 for
EAGLE-3 here; report the new value without correcting it.

### B3. LoRA-mixture builder

**Goal.** `followspec/mixture.py`: one PEFT adapter equal to s · Σ w_i c_i B_i A_i
(§5.4), loadable by vLLM multi-LoRA.

**Steps.** Concatenate factors as in §5.4 and save with scaling 1 (alpha =
new rank, rsLoRA off). Handle differing ranks, alphas, rsLoRA, dtypes and
target-module sets (union; missing modules contribute zero). Check the
engine's maximum LoRA rank and refuse mixtures that exceed it, reporting the
cap.

**Acceptance tests.** One-hot w with s = 1 reproduces the source adapter's
weight update and logits; s = 0 reproduces the base; three random mixtures of
three adapters (s ∈ {0.5, 1.0, 1.5}) match directly merged weights on 16
prompts within bf16 tolerance (report max absolute and relative differences);
one mixture generates through vLLM multi-LoRA.

### B4. Workload builder

**Goal.** Evaluation and training prompt sets per derivative.

**Steps.**
1. SPEED-Bench Qualitative split: obtain the official release, record source
   URL, version and file hash; sample 128 prompts stratified by category with
   a fixed seed.
2. Magpie generator: feed the derivative its chat template's user-turn prefix
   and let it write the user query; stop at end of turn. Use the published
   Magpie sampling settings and record them. Qwen3 runs in non-thinking mode.
3. Filter: length 10–1,000 characters; exact and near-duplicate removal
   (MinHash); record detected language.
4. Per derivative: 64 evaluation prompts. Per bank child: 500 training prompts
   from a different seed. Shared general training pool: 20,000 prompts from a
   public instruction dataset disjoint from SPEED-Bench (record which).

**Acceptance tests.** Hash check shows no overlap between any training and
evaluation prompt, or with SPEED-Bench; duplicate rate reported; 10 prompts
each from 5 derivatives pasted into the journal for spot checks.

### B5. On-policy data generation and feature capture

**Goal.** Training data for every arm in §5.5.

**Steps.**
1. Generate child responses with vLLM multi-LoRA for every bank child and
   mixture (settings §5.4); base responses for PO-D and the parent share.
2. Feature capture: run the base and the child target on each child-generated
   sequence; capture the drafter's tap hidden states (read layer IDs from the
   drafter config) and what the trainer needs for target distributions (final
   hidden states or top-k logits). PO-T uses the base pass on child sequences.
3. Decide online versus offline capture: online if speculators supports LoRA
   targets in that mode; otherwise offline, with a storage estimate written in
   the journal before any large run.
4. Write shards in the trainer's expected format, with a manifest per arm.

**Acceptance tests.** Decoded strings and assistant-only loss masks for five
samples per arm in the journal; captured features match a fresh forward pass
within tolerance on three samples; features with a scale-0 child equal the
base's exactly, and with a real child differ; per-arm token counts reported
and matched to §5.4.

### B6. FollowSpec trainer (EAGLE-3)

**Goal.** Train all arms in §5.5 from one code path.

**Steps.** Extend speculators' EAGLE-3 trainer (or SpecForge, if a better fit;
record the choice): multi-target dataset with per-sample target ID and paired
base features; arm presets as config files; the delta-consistency loss of
§5.4 at every train-time-test step; separate logging of each loss term;
checkpoint export loadable by vLLM.

**Acceptance tests.** (a) The delta term is zero when the drafter's shift
equals the target's exactly; (b) it is unchanged when a per-prefix constant is
added to either log-distribution; (c) no gradient flows through the
base-feature drafter pass inside the delta term; (d) λ = 0 reproduces the
stock trainer's loss on a fixed batch to 1e-6; (e) loss falls when
overfitting 64 samples; (f) a config-diff tool shows the four arm presets
differ only in their intended fields; (g) an exported checkpoint runs in B2.

### B7. Held-out evaluation driver and Gate 3 report

**Goal.** Schedule B2 cells for checkpoints × derivatives × K and aggregate.

**Steps.** Compute per derivative A01 and A11 (per seed and seed-averaged);
paired differences of FS against each arm; bootstrap 95% intervals over
derivatives (10,000 resamples); win rate; worst-decile retention; parent
retention TOST at 2%. Emit `reports/GATE-3.md` from a template, plus CSVs.

**Acceptance tests.** On synthetic data with a known effect, intervals cover
the truth at the nominal rate; the same checkpoint evaluated twice gives a
difference interval that includes zero.

### B8. Covariates

**Goal.** Per derivative: (1) relative weight-update norm per module type;
(2) KL(p_derivative ‖ p_base) averaged over tokens of the derivative's own
generations on its 64 evaluation prompts; (3) relative L2 and cosine
displacement of hidden states at the EAGLE-3 tap layers on the same
sequences; (4) relative LM-head change; (5) chat-template change; (6) the
derivative's probability mass outside EAGLE-3's draft vocabulary.

**Acceptance tests.** The base against itself gives zeros; a known ledger
child gives nonzero values; runtime per derivative reported.

### B9. Transport-cell scorer

**Goal.** Offline cells a(f, p) for features f and labels p in {base,
derivative}: first-position teacher-forced top-1 agreement, distribution
overlap Σ min(p, q), and forward KL, on sequences generated by the
derivative; per-position versions along the drafter's unroll. For DFlash,
swap the LM head as a third factor when the derivative changes it. Report
label shift, transport and transport ratio R (§5.2, proposal definitions).

**Acceptance tests.** Across at least 10 derivatives, the diagonal cells track
vLLM A00 and A10: Spearman correlation of at least 0.8, and the same sign of
A10 − A00 for at least 90% of derivatives. Hybrid cells are labeled
diagnostic in every output.

### B10. DFlash and Qwen3 training paths

**Goal.** Run M6. DFlash via speculators (0.5.0 or later,
`--speculator-type dflash`) or SpecForge, with the delta term at every masked
block position; Qwen3-8B with the RedHatAI EAGLE-3 drafter in non-thinking
mode. **Acceptance:** B6's tests (a)–(g) for each path.

### B11. EAGLE 3.1 baseline pipeline

**Goal.** Train an EAGLE 3.1 drafter for Llama-3.1-8B-Instruct with TorchSpec
or SpecForge on Open-PerfectBlend regenerated by the target (the SpecBundle
recipe), with FC normalization and post-norm. **Acceptance:** loads in the
pinned vLLM; base acceptance on SPEED-Bench Qualitative at K = 4 at least the
RedHatAI EAGLE-3's, or the shortfall reported.

### B12. Analysis and figure scripts

**Goal.** Deterministic scripts producing every exhibit in §11.3 from
artifacts and aggregate CSVs, into `paper/figures/` (PDF + PNG), each with a
JSON sidecar listing source run IDs. **Acceptance:** two regenerations are
byte-identical; every plotted number traces to a run ID.

### B13. Number-to-ledger checker

**Goal.** Every number in the paper is a LaTeX macro in `paper/numbers.tex`,
generated from aggregate CSVs. A checker in the style of
`scripts/verify_ttcl_paper.py` re-derives every macro and fails on mismatch,
and flags hard-coded numbers in results sections. **Acceptance:** a
deliberately altered number is caught.

### W1. LaTeX skeleton

**Goal.** Official ACL style files (acl-org/acl-style-files) in review
(anonymous) mode. Two main files, `paper/method/main.tex` and
`paper/atlas/main.tex`, sharing `paper/shared/` (introduction opening,
background, atlas setup), `paper/numbers.tex` and `paper/figures/`. Both
include a Limitations section. **Acceptance:** both compile cleanly with
latexmk; page counts reported.

---

## 8. Operator runbook (Claude Code)

### 8.1 Operator loop

Run this loop every 30–60 minutes while jobs are active, and at the start of
every session:

1. Pull main. Read §1, §4, `notes/OPERATOR.md`, and every journal updated
   since your last check.
2. **Verify reviews.** For each task in `review`, re-run its acceptance tests
   from a fresh checkout. Pass: set `done`. Fail: set `in progress`, write
   what failed in the task's journal, and assign it back.
3. **Launch.** Start every job whose dependencies are `done`, in the priority
   order of §8.2, unless the pause marker is present or a gate forbids it.
   Record run IDs in `notes/OPERATOR.md` and in the task's journal.
4. **Monitor.** Queue state, GPU utilization, log tails, throughput, disk use,
   ETA for each running job.
5. **Triage** anything failed or suspicious using §8.3.
6. **Collect.** Validate each finished run (§8.4), draft its ledger entry
   (§10.1), update the task's Evidence column and §1.
7. **Save state** in `notes/OPERATOR.md` before ending the loop.

### 8.2 Resource policy and priorities

- **Critical path first:** M1 → M2 → M3 → M4 (Gate 3 depends on it), then A4,
  A7, A6, A5, then P1 (M5, M6, M7, A8, A9), then P2.
- **Placement:** 40 A40s (site `heck`) for A1–A8 inference and covariates; the ICE
  cluster's H100/H200s (site `ice`) for M2 data generation, all training, and evaluation
  of trained drafters; the 4 dedicated H200s (heck-srv6) for A9 timing only, with no
  other jobs. Never mix GPU types within one comparison (`sites/README.md`).
- **Jobs are idempotent and resumable.** One run ID per job:
  `<task>-<base>-<drafter>-k<K>-s<seed>-<YYYYMMDDHHMM>`. Never overwrite an
  artifact directory; replicates get new IDs.
- **Book ahead.** If the cluster queue would delay the critical path, tell the
  owner in §1 "Owner action needed".

### 8.3 Failure triage

| Class | Symptoms | Action |
| --- | --- | --- |
| Infrastructure | Node loss, preemption, NCCL timeout, download or network errors | Retry automatically up to 2 times; then escalate in §1 |
| Out of memory | CUDA OOM | Reduce batch size or max tokens only if comparability is unaffected; for training arms apply the same change to all arms; record in the config and journal |
| Config or path | Missing file, wrong ID, bad flag | Fix the config, rerun, journal it |
| Code bug | Exception in project code, shape errors | Small obvious fixes (typo, import, path) on branch `claude/fix-<id>`, re-run tests, journal; anything touching core logic becomes a `FIX-n` row for Codex with run ID, logs and a minimal repro |
| Training divergence | NaN or exploding loss | Restart once from the last checkpoint with the same config; if it repeats, stop, file `FIX-n`, tell the owner |
| Silent anomaly | Acceptance outside [1, K+1]; identical results across conditions; base A00 drifting beyond the noise floor; implausible effect sizes | Stop downstream use, mark the run `suspect` in `notes/OPERATOR.md`, investigate, file `FIX-n`; never explain it away in a report |

After the protocol freeze (Wed 9 am), no change to evaluation code without an
owner decision recorded in §13.

### 8.4 Run validation (before any number is used)

- `config.json` complete: model IDs with revisions, engine version equal to
  the lock file, K, seed, prompt-file hash, code commit.
- Per-prompt record count equals the prompt count.
- Every acceptance length lies in [1, K + 1].
- Model revisions match the frozen manifests.
- No two runs claim the same cell unless marked as replicates.

### 8.5 Daily report (`reports/YYYY-MM-DD.md`, ready by 7:00 am ET)

1. **Status**: a copy of §1.
2. **Done since last report**: tasks moved to `done`, with evidence links.
3. **Runs**: launched, finished, failed (run IDs).
4. **Key numbers**: with n and intervals; no interpretation beyond them.
5. **Incidents and anomalies**: what happened, what was done.
6. **Decisions needed**: each with a recommended default.
7. **Today's critical path**: what must finish today for the next gate.
8. **Risks to the deadline**.

### 8.6 Gate reports (`reports/GATE-n.md`)

- **Gate 1:** engine version and lock; every A1 cell; timings; LoRA versus
  merged; noise floor; recommendation (pass, or fallback per §3.1).
- **Gate 2:** each §9 check with evidence, per pipeline; list of pipelines
  cleared for P0 use.
- **Gate 3:** the B7 output: per-arm tables, per-derivative paired
  differences with bootstrap intervals, win rates, parent TOST, ledger
  children results; the §3.1 decision rule applied mechanically; caveats.
- **Gate 4:** freeze inventory: final run list, ledger entries, regenerated
  figures, number-checker result.

### 8.7 Analysis duties

Using B12 scripts: retention distributions by derivative type and drafter;
relative loss against K with Proposition 1's prediction overlaid; regression
of target shift on the B8 covariates with cross-validated R²; transport
ratios; per-derivative FS gains. Label anything beyond the numbers as an
"observation for the owner".

### 8.8 `notes/OPERATOR.md` layout

Keep these headings, newest information first: **Now** (time, sprint day,
next gate); **Active jobs** (run ID, task, cluster, started, ETA, status);
**Queue** (ready to launch next); **Open incidents**; **Recently verified**;
**Handoff** (what the next operator session must do first).

---

## 9. Verification protocol

Several of the project's ten retractions traced to silent pipeline bugs, such
as the EXP-MTH-026 data-path defect. Every check below must pass before a
result is used. Codex writes the tests; the operator re-runs them; the owner
reviews them at Gate 2.

| Check | Requirement | Applies to |
| --- | --- | --- |
| Golden cells | Base A00 reproduced within the noise floor before any sweep; the EXP-MTH-018 narrow LR 2e-4 child reproduces its drift in sign and rough size | B2, A1, A4, A7 |
| Noise floor | Re-estimated on the pinned engine from 20 base A00 replicates | A1 |
| Data paths | Decoded strings and loss masks inspected for 5 samples per path | B4, B5, B6 |
| Mixture equals merged | Within bf16 tolerance on 16 prompts | B3, M1 |
| Feature capture | Captured features equal a fresh forward pass; scale-0 child equals base | B5 |
| Leakage | No test derivative above cosine 0.9 with any bank adapter; prompt sets disjoint | A2, M1, B4 |
| Matched configs | Arms differ only in intended fields, checked from logged configs | B6, M3 |
| Transport validity | Offline diagonal cells track vLLM (Spearman ≥ 0.8; same sign for ≥ 90%) | B9, A8 |
| Protocol freeze | Evaluation code frozen from Wed 9 am; changes need §13 approval and reruns | All evaluation |
| Traceability | Every paper number is a macro re-derived from CSVs by B13 | Paper |

---

## 10. Records

### 10.1 Ledger entries

Every run that produces a number gets a draft entry `EXP-ATL-NNN` in the
project ledger with all seven mandatory fields: **ID + title**; **Landed**
(ISO date and campaign); **Status** (`pilot` until the owner promotes it to
`paper-grade`; also `diagnostic`, `superseded`, `invalid`); **What / why**
(2–4 sentences); **New in this experiment**; **Artifacts** (a path that
resolves); **Config + results** (hyperparameter table and results table with
every seed and condition, effect sizes and uncertainty). Add **Caveats**, or
write "none known". Never delete an entry; superseded entries get a pointer.

### 10.2 Journals

`notes/<TASK-ID>.md`, append-only. Each entry starts with an ET timestamp and
the agent name, then: what was done, commands, results, decisions, next step.
Each session ends with a **Handoff** entry.

### 10.3 Git

Remote `origin` = `https://github.com/shrenikbhansali/SpecTLM-NAACL` (private), shared by every site (§13 D-18). One
`main` holds code, this file, notes, ledger and reports for all sites; site differences live only in `sites/<site>.env`
(protocol in `sites/README.md`). Pull with rebase before editing shared files and push right after committing. Codex
works on `codex/<TASK-ID>` and merges after tests pass; the operator's small fixes go on `claude/fix-<id>`; both push
their branches. Commit messages start with the task ID. Every run records the commit and the pushed `run-*` tag it ran from.

---

## 11. Paper

### 11.1 Outlines (8 pages of content; Limitations, ethics, references and appendices are outside the limit)

**Method framing**

| § | Section | Pages | Content |
| --- | --- | --- | --- |
| 1 | Introduction | 1.0 | Derivatives outnumber drafters; contributions |
| 2 | Background and theory | 1.0 | Feature-conditioned drafters; target versus workload shift; Propositions 1–2 |
| 3 | How frozen drafters fare | 1.25 | The atlas, compressed: losses by type, depth amplification, predictors |
| 4 | FollowSpec | 1.0 | Derivative-distribution training, mixtures, delta-consistency objective (Algorithm 1) |
| 5 | Experimental setup | 0.75 | Bank and temporal holdout, arms, metrics |
| 6 | Results | 1.5 | Held-out gains over arms, parent retention, ablations, second family |
| 7 | Analysis | 0.5 | Transport before and after training; which derivatives gain |
| 8 | Related work | 0.5 | Positioning |
| 9 | Conclusion | 0.25 | Takeaways |

**Atlas framing**

| § | Section | Pages | Content |
| --- | --- | --- | --- |
| 1 | Introduction | 1.0 | Problem, why now, contributions |
| 2 | Background and setup | 0.75 | Drafters, derivatives, the two shifts, four-cell measurement |
| 3 | The atlas | 1.0 | Pools, filters, workloads, drafters, metrics |
| 4 | How much do drafters lose? | 1.5 | Target shift by type, the tail, workload shift for contrast |
| 5 | Depth and architecture | 1.0 | Proposition 1; loss against K; EAGLE-3 vs DFlash vs EAGLE-v1 |
| 6 | What predicts the loss? | 1.0 | Covariates, regression, a practical retraining rule |
| 7 | How much do drafters inherit? | 0.75 | Proposition 2; transport ratios |
| 8 | Related work | 0.5 | Positioning |
| 9 | Conclusion | 0.25 | Takeaways; FollowSpec as future work |

Mandatory and appendix material: Limitations (one base family in the main
text if Qwen3 slips, greedy primary, public derivatives as a convenience
sample, acceptance as the main metric); ethics statement (licenses, no weight
redistribution); Appendix A derivative list with IDs, revisions, licenses,
types; B protocol and engine versions; C proofs; D per-derivative results and
ledger children; E (method framing) training details, arm configs, bank list.

### 11.2 Writing schedule

| Day | Writing work | Who |
| --- | --- | --- |
| Thu Oct 8 | Shared sections: introduction opening, background and theory, atlas setup | Owner; Claude Code drafts from §5 on request |
| Fri Oct 9 | Results and analysis sections from B12 exhibits | Owner with Claude Code |
| Sat Oct 10 | Complete draft; related work; limitations; ethics | Owner |
| Sun Oct 11 | Self-review (§11.5), anonymization, appendix, checklist, number checker | Owner; Claude Code runs B13 and lints |
| Mon Oct 12 | Final read; submit by 8 pm ET | Owner |

### 11.3 Exhibits

| Exhibit | Method framing | Atlas framing | Source tasks |
| --- | --- | --- | --- |
| Figure 1 | Frozen vs FS retention per held-out derivative | Retention distribution per drafter, by derivative type | A4, A7, M4 |
| Figure 2 | Atlas retention and depth (compressed) | A10 against A00 per derivative | A4, A7 |
| Figure 3 | Per-derivative FS gains over each arm | Relative loss against K, observed vs Proposition 1 | M4 / A4 |
| Figure 4 | Transport before and after FS | Transport ratio by derivative type | A8 |
| Table 1 | Arms and what each isolates | Pool composition by type | A2, M3 |
| Table 2 | Main results by arm, with parent retention | Predictor strength (cross-validated) | M4 / A6 |
| Appendix | Ablations (M5), generality (M6), EAGLE 3.1 (M7), speedups (A9), full per-derivative tables | Speedups (A9), per-derivative tables, ledger children (A5) | — |

### 11.4 ARR requirements and checklist

- [ ] Official ACL style, anonymous review mode, compiles without warnings
- [ ] At most 8 pages of content (4 for a short paper)
- [ ] Limitations section present (missing → desk reject)
- [ ] No names, affiliations, acknowledgements or identifying links; Spec-TLM findings described in the third person
- [ ] Every author has an OpenReview profile and completed ARR reviewer registration by Oct 12
- [x] Not under review elsewhere: the TTCL workshop paper (EXP-SUB-001) was never submitted or published
- [ ] Responsible NLP checklist: limitations (A1), risks (A2), licenses of every model and dataset (B)
- [ ] Research area: efficiency
- [ ] B13 checker passes; every number traced to a ledger entry
- [ ] Pre-registered predictions reported as made, including misses

### 11.5 Self-review: objections a strong reviewer will raise

| Objection | Where the paper answers it |
| --- | --- |
| "This is just data augmentation." | PO-D and PO-T hold prompts and response text fixed while removing target diversity; MVD and M5 ablations isolate mixtures and the delta term |
| "Per-child adaptation is cheap." | One-time FS cost against per-child costs (EDA reports 2.0 hours and 127 MB per child; Osprey 48 H100-hours per target) |
| "EAGLE 3.1 already made drafters robust." | M7 row, or a stated limitation if M7 slips |
| "Osprey already solved robustness." | Osprey addresses workload shift; the four cells separate it from target shift |
| "Fine-tunes barely hurt modern drafters." | The atlas reports the full distribution; Proposition 1 and the depth results |
| "Hand-picked fine-tunes." | Stratified public pools; temporal and uploader holdout; derivatives as the unit of analysis |
| "Acceptance is not speed." | A9 wall-clock on dedicated GPUs |
| "It hurts the base model." | Parent retention by TOST |

### 11.6 Claims to avoid

Not "first" to show fine-tuned targets degrade drafters (Hong et al., EDA,
FlexSpec); to adapt drafters to fine-tuned targets (EDA, Predibase Turbo
LoRA); a robust or reusable drafter (Osprey, EAGLE 3.1, OmniDraft);
version-agnostic drafting (FlexSpec); delta distillation (Delta-KD, OPD²); a
speculative-decoding benchmark (SPEED-Bench, Spec-Bench). Safe phrasing: "to
our knowledge, the first method that trains a feature-conditioned drafter for
zero-shot transfer across the derivatives of its base, evaluated on held-out
public derivatives with target shift separated from workload shift."

---

## 12. Risks

| Risk | Mitigation |
| --- | --- |
| Silent bug in agent-written code | §9 checks; operator re-runs every acceptance test; protocol freeze |
| Critical path (M1 → M4) slips past Thursday | Bank work starts Tuesday in parallel with the atlas; atlas framing as fallback |
| FS ties the controls | Atlas framing; report the tie honestly |
| Engine breaks EAGLE-3 + LoRA or DFlash | Gate 1 fallback to the 0.17.1 harness; never mix engines |
| Cluster queueing | Book allocation now; critical path first; seeds before extra arms |
| Storage for full fine-tunes and features | Stage each model once on shared storage; storage estimate before offline capture |
| Pools shrink after filters | Over-sample about 100 candidates per base |
| Atlas shows little loss | The tail and its predictors carry the atlas; method gains judged on derivatives that do lose |
| Offline transport fails validation | Move to appendix; propositions stand alone |
| Owner review becomes the bottleneck | Owner reviews gate reports and tests, not code |
| Writing squeezed | Shared sections start Thursday; hard freeze Saturday noon |
| Overclaiming | Claims fixed at the freeze; B13 checker; §11.6 |

---

## 13. Decision log

*Owner decisions only. The operator may record a decision the owner states,
citing where it was stated.*

| ID | Date | Decision | Status |
| --- | --- | --- | --- |
| D-01 | 2026-10-05 | Submit to the ARR October 2026 cycle; commit to NAACL 2027 | Decided |
| D-02 | 2026-10-05 | Run atlas and method tracks in parallel; Gate 3 chooses the framing by the §3.1 rule | Decided |
| D-03 | 2026-10-05 | Codex builds; Claude Code operates; owner decides | Decided |
| D-04 | 2026-10-06 | **Cutoffs as drafted:** Llama bank < 2025-07-01, Qwen3 bank < 2026-01-01; test = later uploads minus bank authors (A2: Llama test 50, Qwen3 46). Bank dedup (cos > 0.95): keep the adapter with more downloads (ties: earlier upload). Owner delegated all open decisions to claude-ops in chat (2026-10-06 01:31 ET: "make the best decision… academic paper… keep the bar low as long as the story becomes stronger"). Entered by claude-ops | Decided |
| D-05 | 2026-10-06 | **Predictions §6.3 adopted as written** and preregistered in `ledger/EXP-ATL-000-predictions.md` (timestamped, hashed) before A4/M3; all reported later, including misses. Owner delegated all open decisions to claude-ops in chat (2026-10-06 01:31 ET: "make the best decision… academic paper… keep the bar low as long as the story becomes stronger"). Entered by claude-ops | Decided |
| D-06 | 2026-10-06 | **§5.4 hyperparameters accepted as written**, with D-11 (top-k renormalization). Qwen3 bank (21 after dedup) is used as is for M6, and the shortfall vs the 30–60 target is stated. Owner delegated all open decisions to claude-ops in chat (2026-10-06 01:31 ET: "make the best decision… academic paper… keep the bar low as long as the story becomes stronger"). Entered by claude-ops | Decided |
| D-07 | 2026-10-05 | The TTCL workshop paper (EXP-SUB-001) was never submitted or published; no conflict | Decided |
| D-08 | 2026-10-05 | **Gate 1 PASS**: engine locked to vLLM 0.31.0 (`atlas/env/requirements.lock`, sha256 deb579cd…) for all sprint numbers. Owner reply to codex-1 ~22:10 ET: "Approve PASS and fresh compilation per cell" (notes/B2.md, 22:11 entry); evidence reports/GATE-1.md. Entered by claude-ops | Decided |
| D-09 | — | Gate 2 outcome | Pending |
| D-10 | — | Gate 3 outcome and framing | Pending |
| D-11 | 2026-10-05 | Delta-consistency term (§5.4): renormalize the child's p_c within the top-k set V_k for both d̄ and the variance weights, so the term is invariant to additive log constants (§7 B6 test (b)). Owner reply to codex-1 in chat, "Normalize within top-k (recommended)", recorded in notes/B6.md at 17:18 ET; entered here by claude-ops. No other §5.4 default changes; D-06 is still pending | Decided |
| D-12 | 2026-10-05 | Lift the Sep 11 experiment pause for the NAACL sprint (small builder acceptance runs and operator jobs whose dependencies and preflight pass; no restart of historical campaigns). Owner message to codex-1: "if there are pause markers we can lift, lift them so we can begin running GPU jobs ... if the relevant code ... has been built". Recorded before removal in `notes/PAUSE-LIFT-20261005.json`; marker archived at `artifacts/pause_archive/20261005/`; marker absent from 17:32 ET. Entered here by claude-ops | Decided |
| D-13 | 2026-10-05 | Use the existing write-capable Hugging Face token for reads/downloads only; never upload or mutate Hub resources (AGENTS rule 9 amended). Owner to codex-1: "Just use the token with write access, and change the AGENTS.md accordingly" (cited in notes/B1.md 16:5x and notes/BUILD-AUDIT-20261005.md item 7; AGENTS.md commit ff2ef3c). Entered here by claude-ops | Decided |
| D-14 | 2026-10-05 | Atlas cells use a **fresh vLLM compile per cell** (`VLLM_CACHE_ROOT=<run>/vllm_cache`); child/derivative repeats are reported separately. Same owner reply as D-08. The noise-floor choice (GATE-1 decision 3) and DFlash replication (decision 4) remain open. Entered by claude-ops | Decided |
| D-15 | 2026-10-05 | Work as fast as possible: do not wait for gate calendar dates or another "continue"; advance as soon as dependency checks pass. Failed acceptance tests are not waived and thresholds are unchanged. Owner to codex-1 (notes/B2.md, 22:11 entry). Entered by claude-ops | Decided |
| D-16 | 2026-10-05 | A2 coherence filter (FIX-1) degeneracy criterion: flag an answer if it is empty, ends immediately, or one repeated 4-gram covers **strictly more than 50%** of its generated token positions (alongside MASTER's PPL ≤ 2× base and 10-prompt check). Owner reply to codex-1: "Approve the 50% repeated-4-gram criterion" (notes/FIX-1.md 22:39; proposed before outputs were inspected). Entered by claude-ops | Decided |
| D-17 | 2026-10-05 | Transport decomposition (B9/A8): label_shift = a(base features, child labels) − a(base, base); transport = a(child, child) − a(base, child); R = transport / (−label_shift), undefined when the denominator is 0. Owner approval to codex-1 (notes/B9.md 23:19). Entered by claude-ops | Decided |
| D-18 | 2026-10-05 | Repository on GitHub, private `shrenikbhansali/SpecTLM-NAACL`; **one `main` plus per-site config** (`sites/heck.env`, `sites/ice.env`), no long-lived site branches; the ICE Slurm cluster (H100/H200) is the training/data-generation site. Owner answers to claude-ops in chat (2026-10-05 23:53 ET). Entered by claude-ops | Decided |
| D-19 | 2026-10-06 | ICE is down until Thu Oct 8: all work runs on heck A40s until then, with the method data path (B5 generation, online feature capture, M2/M3 on A40s) prioritized and running in the background alongside the atlas track (§3.2). Owner instruction to claude-ops in chat (2026-10-06 00:01 ET). Entered by claude-ops | Decided |
| D-20 | 2026-10-06 | **B3 validation:** mixture correctness is judged by fp32 equivalence with directly merged weights (max abs < 1e-4 on 16 prompts; all 7 cases pass) plus vLLM multi-LoRA generation (passes). The bf16 gaps (0.31–0.375) are of the same order as a single adapter vs its own bf16 merge (0.28), i.e. rounding of the merged reference, and are reported, not used as a gate. B3 → review for operator re-run. Owner delegated all open decisions to claude-ops in chat (2026-10-06 01:31 ET: "make the best decision… academic paper… keep the bar low as long as the story becomes stronger"). Entered by claude-ops | Decided |
| D-21 | 2026-10-06 | **B5 token matching (T):** preregistered rule from codex-1: keep full paired prompts, trim child and base responses to the shorter of the pair, keep the originals, log every trim; arm budgets are matched on post-trim tokens. Owner delegated all open decisions to claude-ops in chat (2026-10-06 01:31 ET: "make the best decision… academic paper… keep the bar low as long as the story becomes stronger"). Entered by claude-ops | Decided |
| D-22 | 2026-10-06 | **A00/A10 engine setting (L):** for every LoRA derivative, run A00 with `--enable-lora` and the same max rank as its A10 (FIX-2 flag), so the pair differs only in the adapter. All B4-rendered workloads use exact token input (`--use-prompt-token-ids`, FIX-2). Full-weight derivatives keep LoRA off on both sides. Owner delegated all open decisions to claude-ops in chat (2026-10-06 01:31 ET: "make the best decision… academic paper… keep the bar low as long as the story becomes stronger"). Entered by claude-ops | Decided |
| D-23 | 2026-10-06 | **Magpie degenerate outputs (M):** no semantic filter. A derivative's own-domain workload = its valid self-generated prompts after the existing B4 filters (exact/near dedup removes repeated refusals). If fewer than 64 remain after oversampling up to 5× the budget, evaluate it on the general set only and flag `own_domain=unavailable`; embedded-answer prompts are kept as the derivative's own distribution. Owner delegated all open decisions to claude-ops in chat (2026-10-06 01:31 ET: "make the best decision… academic paper… keep the bar low as long as the story becomes stronger"). Entered by claude-ops | Decided |
| D-24 | 2026-10-06 | **Noise and replication (GATE-1 3–4):** one fresh-compile cell per derivative × condition (the derivative is the unit of analysis); report the measured floors (base 512-tok SD 0.0029; LoRA SD 0.0080) and add 3 fresh-compile replicates for 5 LoRA derivatives as a per-type floor. DFlash: native K = 10 primary on all derivatives, K = 4 on a 20-derivative subset; 3 base replicates per K. Owner delegated all open decisions to claude-ops in chat (2026-10-06 01:31 ET: "make the best decision… academic paper… keep the bar low as long as the story becomes stronger"). Entered by claude-ops | Decided |
| D-25 | 2026-10-06 | **A5 child set:** one child per distinct historical configuration (38 drift + 7 null-drift), seed 0, final window, own historical eval split, 128 tokens, K = 4 (K = 2, 8 for 10 spanning the drift range). **License policy:** no expansion (current pools exceed §5.7). Owner delegated all open decisions to claude-ops in chat (2026-10-06 01:31 ET: "make the best decision… academic paper… keep the bar low as long as the story becomes stronger"). Entered by claude-ops | Decided |
| D-26 | 2026-10-06 | **Compute until ICE returns:** heck-srv6 H200s may be used for M3 training whenever free (training hardware does not enter acceptance comparisons); all acceptance evaluations (A00/A10/A01/A11) stay on A40s. **B11/M7 (EAGLE 3.1 baseline) deprioritized** to a stated limitation unless a public recipe appears. Before M3, one longer overfit check (≥ 30 steps) is run if it takes < 30 min. Owner delegated all open decisions to claude-ops in chat (2026-10-06 01:31 ET: "make the best decision… academic paper… keep the bar low as long as the story becomes stronger"). Entered by claude-ops | Decided |
| D-27 | 2026-10-06 | **M1/M2 recipe (Llama, EAGLE-3), matched and simple.** (1) FS targets = the 33 frozen bank adapters + up to 30 admitted mixtures (§5.4 sampling, fixed seed; admission = training-general PPL ≤ worst bank child; at most 2 rounds of 30 candidates; if < 30 pass, use those admitted, ≥ 20 required). (2) **Equal per-arm sample counts, 50:50 composition everywhere:** MVD uses 1,000 samples per bank child (its 500 Magpie training prompts + 500 general); FS uses round(33,000 / n_FS_targets) per target, half its own Magpie, half general. Both arms total ≈ 33k child samples. (3) Parent share: 25% of each arm's final samples are base responses to general prompts (disjoint from all child-assigned general prompts). (4) PO-D = FS prompts with base responses/features/labels; PO-T = FS child-generated responses with base features/labels. (5) General prompts come from general20000 by a seeded disjoint split; generation 512 tokens, T 0.6, top-p 0.95. (6) Paired trimming per D-21. Exact token/step equality across arms may be reached by deterministic, logged truncation of the sample-list tail (no resampling); the exact final token count is recorded (target "≈30M" is a guide, not a constraint). (7) Seeds 0, 1, 2. Owner-delegated (chat 01:3x ET, 2026-10-06). Entered by claude-ops | Decided |
| D-28 | 2026-10-06 | **Bank children with too few training prompts:** after FIX-5 oversampling (6,400-candidate budget), any Llama bank child still short of 500 valid training queries is dropped from the M1/M2 bank (recorded with its count; never padded with repeats or partial sets). D-27 counts are recomputed on the remaining bank (MVD 1,000 per remaining child; FS round(1,000·n_bank / n_FS_targets)). Owner-delegated (chat 01:3x ET). Entered by claude-ops 2026-10-06 04:40 | Decided |
| D-29 | 2026-10-06 | **M1 mixtures:** (a) round 1 admitted 29/30 (training-general PPL ≤ worst bank child); **no round 2**: 29 ≥ 20 satisfies D-27 and saves ~30 GPU jobs. (b) **Mixture-source policy:** admitted mixtures and the original source/admission universe are retained even if a source bank child is later dropped under D-28; a mixture is a separate target with its own prompts and passed admission on its own. Dropping a child removes only that child's own training samples. No candidates are redrawn and admission is not re-run. Owner-delegated (chat 01:3x ET). Entered by claude-ops 2026-10-06 05:36 | Decided |
| D-30 | 2026-10-06 | **Derivatives that ship no chat template** (7 Qwen3: `YixuanEvenXu/Qwen3-8B-HIP-adapter`, six `zenlm/zen-*`): their tokenizer is identical to the base (B1), so the general set is rendered with the base Qwen3 template; own-domain workload unavailable (Magpie needs a user-turn prefix); stated as a caveat. Owner-delegated. Entered by claude-ops 2026-10-06 06:45 | Decided |
| D-31 | 2026-10-06 | **A4/A7 cell settings:** batch size 8 for every atlas sweep cell (matched across A00/A10; per-request counters keep the metric exact), max_new_tokens 512, exact token input, fresh compile; 5 batch-8 base replicates per base at K = 4 check the noise floor at this setting. Cuts A4 from ~7.5 h to ~2.5 h on ~20 A40s. Owner-delegated. Entered by claude-ops 2026-10-06 06:52 | Decided |
| D-32 | 2026-10-06 | **Zero-step prompts** (requests with no speculative step, e.g. immediate EOS): the harness records them with counters and a flag instead of aborting the cell; analyses exclude them **pairwise** (A00/A10, A01/A11 compared on prompts with ≥ 1 step in both cells) and report the excluded count per derivative. Owner-delegated; evaluation-code change lands before the Wed 9 am freeze (FIX-6). Entered by claude-ops 2026-10-06 07:48 | Decided |
| D-33 | 2026-10-06 | **Supersedes D-29(b) (owner, direct):** "Exclude affected mixtures and create a fresh plan." Mixtures using any D-28-dropped bank child are excluded (6 of the old 29); a fresh M1 plan uses only the 30 eligible bank children, 60 new candidates (same seed/sampling/reference), PPL bound recomputed on the remaining bank, original D-27 two-round rule (≥ 20 after at most 2 rounds). Old plan/admission kept as historical evidence. Owner reply to codex-1 (notes/FIX-4.md 12:45). Entered by claude-ops 2026-10-06 13:07 | Decided |
| D-34 | 2026-10-06 | **M2 validation split:** 512 prompts sampled with seed 20261006 from general20000 (`artifacts/M2_inputs_20261006/validation_general512.jsonl`, hash in its meta file); the planner keeps it disjoint from every child/parent general assignment, and each target generates its own validation responses. Also recorded: owner instruction to codex-1 (14:00) to stop new atlas GPU work until M2 has started; atlas zero-step reruns (FIX-6) wait. Owner-delegated / owner-direct. Entered by claude-ops 2026-10-06 14:01 | Decided |
| D-35 | 2026-10-06 | **M2 Magpie shortfall for 2 mixtures:** r1-03 (364/500) and r1-06 (388/500) exhausted the 6,400-candidate D-23 budget (length rejections; no infrastructure failure). Keep all 30 mixtures: D-27 uses only half of each FS target's samples from its own Magpie (250 with 30 bank + 30 mixtures), which both cover; sample from the available valid queries with the same seed rule. Rejected alternatives: dropping both (28 mixtures, smaller FS universe) or substituting the next-ranked admitted mixtures (new admission and more GPU work). Implemented by FIX-7. Owner-delegated. Entered by claude-ops 2026-10-06 16:15 | Decided |
| D-36 | 2026-10-06 | **M3 batch-step policy: approve `native_split_max_v1` (FIX-12).** Native packing gives 1,291–1,294 optimizer steps across the 12 arm×seed runs; matched controls require equal steps. Approved: deterministic subdivision of existing packed batches to the maximum native count (1,294 everywhere; 15 splits total, ≤ 3 per run, < 0.25% of steps). Selected data, native sample order, 8,192-token ceiling, optimizer, objectives and token budget (10,320,835 per arm) unchanged; no resampling, duplication or truncation. Alternative (keep native packing and hold M3, or unmatched steps) rejected. Operator verified: 338 CPU tests pass at a3492fa (+1 env-only), batch_audit passed, 20 decoded samples/masks valid (FS/PO-D/PO-T paired, PO-D base text). Owner-delegated (chat: 'make the best decision… keep the bar low'). Entered by claude-ops 2026-10-06 19:24 | Decided |

| D-37 | 2026-10-07 | **Feasibility-first method exploration (owner direct):** prioritize a single-seed comparison to decide whether the method direction is worth pursuing; repeated runs/multiple seeds are unnecessary for this exploratory phase. Stop additional Frozen repetitions and defer K2/8 diagnostics; retain seed0 as the fixed pilot seed, independent of outcomes. Preserve existing artifacts and negative findings; focus claims on supported settings with exploratory scope stated. This does not certify the original Gate3 multi-seed criterion. Reduced-budget matched pilot versus full-budget seed0 is being clarified separately. Entered by codex-1 2026-10-07T01:01:14.577600-04:00 | Decided |

| D-38 | 2026-10-07 | **Reduced-budget method pilot approved (owner direct):** run a separate single-seed four-arm pilot with matched tokens/steps and a small fixed K4 held-out panel. Concrete verified budget:1991138tokens/250steps perarm, seed0, same presets and D-36 subdivision, same initial released drafter; existing full-budget seed0 runs continue. Implementation selects a fixed stratified panel by type and seeded identity hash before pilot outcomes, with original prompts/decoding. Exploratory evidence, no Gate3 certification. Native validation may overlap evaluation of a fully trained, sealed checkpoint; validation status remains explicit. Entered codex-1 2026-10-07T01:22:38.379669-04:00 | Decided |

| D-39 | 2026-10-07 | **Exploratory method strengthening approved (owner direct):** controlled target-update strength panel across code/math/language/domain tasks, chosen using Frozen degradation and useful target quality; short single-seed matched lambda ablation 0/0.03/0.1/0.3; compare K4/K8 consistently across arms; reserve fresh held-out prompts/models for confirmation after development selection. Reuse the D-38 250-step/1991138-token corpus and existing lambda0.1/control runs; preserve full-budget D-37 comparison and all exploratory outcomes. Existing frozen evaluation implementation and metric definitions remain unchanged. Separate exploratory settings do not certify Gate3 or establish a predetermined positive conclusion. Entered codex-1 2026-10-07T13:54:44.818801-04:00. | Decided |
| D-40 | 2026-10-07 | **Reorientation (owner, direct, chat 23:xx):** FollowSpec (bank-level method) is not clearly working (EXP-ATL-009/010). Before any new method, establish a robust motivation. Two parallel tracks: **Track T** (heck): find a robust failure mode for target-conditioned drafters (EAGLE-3, DFlash): lineage/sibling post-training, reasoning distillation, RL drift via public checkpoints first, controlled heavy training only if needed ([plan](reports/TRACK-T-plan.md)). **Track I** (ICE): independent (standalone) drafters on fine-tuned derivatives: census, then zero-data / scalable repair; problem brief for external brainstorming ([brief](reports/TRACK-I-independent-drafters-problem.md)). Server assignment proposed by claude-ops (Track T needs the validated A40 atlas harness; Track I is greenfield). Existing atlas, M3/M4, D-38/D-39 results are preserved and reported. Entered by claude-ops 2026-10-07 22:57 | Decided |
| D-41 | 2026-10-07 | **ICE unavailable (owner, direct, ~23:50):** ICE errors out frequently; treat it as down for the rest of the sprint unless the owner reopens it. **Both D-40 tracks run on heck A40s.** Track T (target-conditioned failure hunt) and Track I (independent drafters: census, then zero-data repair) share the A40s. Proposed split: Track T on heck-srv1 + heck-srv3, Track I on heck-srv4 + heck-srv2:0–3, heck-srv5 and heck-srv2:4–7 only when live-free (third-party users). Heavy target training (T2) only as LoRA/A40-feasible runs, else dropped. ICE kit (O2) and FIX-19 parked, not deleted. Acceptance comparisons stay on one GPU type (A40). Entered by claude-ops 2026-10-07 23:33 | Decided |

| D-42 | 2026-10-07 | **Owner direct Track I instruction:** add opt-in independent `draft_model` mode to the cell harness, defaults unchanged, tests first; stage pinned Llama-3.2-1B-Instruct and Qwen3-0.6B/1.7B; stratified 60/174 atlas census with paired A00/A10 and per-position/τ metrics. This authorizes the new mode after the protocol freeze; new I1 cells use one new pinned harness, T1/old cells retain frozen 6da2e42. Placement: T1 srv1/3; I1 srv4 and srv2:0–3. I2 waits for owner brainstorm. Entered codex-1 2026-10-07T23:42:03-04:00. | Decided |
| D-43 | 2026-10-08 | **Exploration plan v2 (proposed by claude-ops from the owner's external brainstorm; exploratory per owner):** probe, in order: Q1 do independent drafters degrade on derivatives (I1 census) vs EAGLE-3/DFlash; Q2 does zero-data per-child KD repair them (small pilot, controls D0/D_B/D_pool); Q3 do repairs transfer between derivatives (small donor bank + cached greedy-agreement probe); Q4 head-only repair (short, capped); Q5 T1 continues. Small n, fast pilots, owner checkpoints Thu ~12:00 / Thu ~22:00 / Fri ~12:00. No gates, thresholds or claims; post-cutoff test pool left untouched for a possible later confirmation. [plan](reports/PAPER-PLAN-v2.md) | Superseded by D-45 |
| D-44 | 2026-10-08 | **Owner direct (chat ~01:50):** test whether the T1 reasoning-distillation failure is real, novel and significant before choosing the paper's motivation: C1 domain vs model shift (teacher-forced agreement; Qwen3 thinking vs non-thinking), C2 dedicated-drafter oracle (`yuhuili/EAGLE3-DeepSeek-R1-Distill-LLaMA-8B`), C3 on-policy RL vs distillation vs KL (more RL checkpoints, Tülu ladder, KL for all T1 models). Exploratory, small n, in parallel with I1/I3; results at the Thu ~12:00 checkpoint. [plan](reports/TRACK-T-plan.md) Phase 1b. Entered by claude-ops 2026-10-08 01:34 | Decided |
| D-45 | 2026-10-08 | **OFFICIAL PIVOT (owner, direct, chat ~02:40):** the paper is about target-conditioned drafters (EAGLE-3, DFlash) on post-trained derivatives. **Study:** which post-training breaks family drafters (distillation / off-lineage post-training breaks them; on-policy RL largely does not; mechanism). **Method:** cheap, data-free repair of the family drafter (self-elicited data; interface-only `fc` re-fit vs LoRA vs full drafter), measured against a dedicated-drafter oracle, plus a triage probe and economics. Supersedes D-43 (exploration plan) and the FollowSpec framing (archived as a negative result). Track I concluded as secondary/contrast (finish I1 Qwen census; no new Track I work). Plan: [PAPER-PLAN-v3](reports/PAPER-PLAN-v3.md); external brief: [ASTRA handoff](reports/ASTRA-handoff-pivot.md). Entered by claude-ops 2026-10-08 02:45 | Decided |
| D-46 | 2026-10-08 | **Plan refinements after external review (owner delegated final decisions to claude-ops):** keep the method-paper framing (study as motivation; story built around the winning repair and its mechanism; contemporary work cited, not avoided). Adopted: P3 matrix with calibration / fc-only / fc-LoRA / decoder-LoRA / fc+decoder-LoRA / full warm-start / one scratch run, checkpoints 50/150/300, three seeds on the winner, oracle-gap recovery metric, GPU-hours incl. data generation; P2 promoted to P0 with a fixed-prefix 2×2 feature-source × verifier crossover, per-layer swaps, top-1 disagreement/margin, top-1 OOV bound, Nemotron reasoning on/off; P1 lineage × training-history labels, ~24 typed checkpoints, checkpoint-level bootstrap; absolute Δp1 primary; 'training-set-free' wording. Rejected: scoping to an analysis-only paper, 36-checkpoint target, vocabulary surgery, EDA reproduction. Title decided after the Thu 12:00 P3 result. [plan §6](reports/PAPER-PLAN-v3.md) Entered by claude-ops 2026-10-08 03:24 | Decided |
| D-47 | 2026-10-08 | **Disk cleanup (owner, direct, ~14:30: "free space as needed"):** heck shared volume at ~410 GB free (fell 776→413 GB between 03:16 and 04:15, then held ~410 GB until 14:30; about half of the burst was ours: P3 checkpoints, P1 downloads). Exception to the never-delete rule, limited to regenerable caches/state: operator deletes `artifacts/<run>/vllm_cache` of finished runs (exit_code present; compile caches only, rebuilt per run under D-14), with a manifest (`artifacts/OPS_disk_cleanup_20261008/`). Further steps only if needed and logged the same way. Results, configs, per-prompt records, checkpoints' model weights and ledger are never deleted. Codex switches new runs to trainable-only intermediate checkpoints and shared-shard exports, pauses P1 downloads below 600 GB free, and adds a 250 GB launch guard. Entered by claude-ops 2026-10-08 14:34 | Decided |
| D-48 | 2026-10-08 | **After the P3 component pilot (claude-ops, owner-delegated final decisions):** method framing = interface-first repair (dense fc re-fit on self-elicited derivative data; full warm-start as the higher-recovery point on the same frontier). R1-Distill at 300 steps: fc 35.5%, fc+decoder-LoRA 37%, full 46%, decoder-only 9.6% of the oracle gap; plateau in steps with 256 examples → next: data scaling 256/1k/4k (+4k generic), 3 seeds, Nemotron/R1-0528-Qwen3 + RL negative control + well-transferring control, DFlash fc vs full, wall-clock, triage. GPUs must not idle. [plan §7](reports/PAPER-PLAN-v3.md) Entered by claude-ops 2026-10-08 14:41 | Decided |
| D-49 | 2026-10-08 | **Scaling extension (claude-ops, owner-delegated):** self-elicited data scaling on R1-Distill-Llama shows fc 36→44% and full 46→57% of the SPEED oracle gap from 256 to 4k examples (one epoch; data and compute scale jointly). Launch one more point overnight: **16k self-elicited examples, one epoch, fc-only and full warm-start**, intermediate trainable-only exports at 25/50/75/100%. If the generic-4k ablation beats self-4k, run generic-16k instead of self-16k. Also estimate the dedicated drafter's training cost from the published EAGLE-3 recipe (card silent) for the economics figure. Freeze remains Fri ~18:00. Entered by claude-ops 2026-10-08 17:29 | Decided |
| D-50 | 2026-10-09 | **Final experiment set + story scope (owner, direct, ~01:50):** scope the paper to the failing class (reasoning-distilled / off-lineage derivatives; flagship R1-Distill-Llama with dedicated reference, Nemotron-Nano second, RL derivatives as no-repair control); write with the strongest version of each result (production RedHatAI family drafter stays primary unless the official yuhuili EAGLE-3 gives a stronger story). SPEED-Bench stays primary (plus MATH-500 reasoning panel); no extra benchmark panel. Run E1 official-drafter variant, E2 n-gram/suffix baselines (new opt-in harness methods authorized), E3 Llama-3.2-1B baseline, E4 scratch at 16k, E5 gap closing (2nd epoch, TTT=K, 64k if time), E6 speedup cost model + 16k timing, E7 Nemotron 16k. [plan §8](reports/PAPER-PLAN-v3.md) Entered by claude-ops 2026-10-09 01:48 | Decided |
| D-51 | 2026-10-09 | **"Stronger" defined (owner, direct, ~15:50):** when choosing between versions (e.g. official yuhuili vs production RedHat EAGLE-3) for the paper, "stronger" means the version on which **the method performs better: the larger repair delta**, not the higher absolute τ. Operationalized by claude-ops as: paired Δτ (repaired − the same drafter's unchanged reuse), same prompts/engine/K, matched data and steps; SPEED-128 primary, MATH-64 secondary; R1 oracle-gap recovery agrees because the oracle is shared. Applied at FIX-24 4k: official > production in 8/8 cells (2 targets × 2 panels × fc/full), every CI excluding 0 (e.g. R1 SPEED fc +0.069 [+0.035, +0.104]; Nemotron MATH fc +0.375 [+0.348, +0.403]; notes/FIX-24.md). Codex's conditional official-16k rule (absolute τ) agrees here; future selections use the delta rule. Operator decision under delegation: official 16k seeds 1–2 on R1 launched 15:55 (artifacts/FIX24_official_seeds_20261009), so either drafter can be primary with 3 seeds; the final primary is chosen on 16k deltas. | Decided |
| D-52 | 2026-10-09 | **Fri 18:00 freeze: method + final experiment list (claude-ops under owner delegation, 18:10; evidence: reports/GATE-D50-freeze-20261009.md, notes/FIX-24.md).** (1) **Method frozen:** interface-first repair of a target-conditioned family drafter on derivative responses to public generic prompts. Two operating points: `fc` re-fit and full warm start; one epoch, native TTT3, generic 16k as the main budget. (2) **Primary drafter = official yuhuili EAGLE-3 (D-51).** Its repair delta exceeds production's in 16/16 paired comparisons (4k and 16k; R1 and Nemotron; SPEED and MATH; fc and full; every CI > 0). R1 16k seed 0 SPEED gap recovery: official full 71.2% vs production 65.2%; fc 58.9% vs 50.5%. Conditional: if official seeds 1–2 (running, ETA ~19:30) reverse the sign of the 3-seed delta on R1 SPEED, production stays primary. Production RedHat (3 seeds) is the robustness row. (3) **Final list = all completed D50 cells** (E1–E7, MATH-500, Nemotron timing, FIX-24 reruns) **plus only these remaining runs:** official R1 16k seeds 1–2 (running); E5c 64k production (running, scaling curve: production 256/1k/4k/16k/64k with official 4k/16k overlaid; no official 64k); official-drafter A40 timing on R1 and Nemotron 16k (b1/b8, same protocol as E6, so main-table speedups use the primary drafter); official R1 16k MATH-500. No other experiments are added. (4) Writing starts Sat; numbers come from operator-verified raw recomputation; FIX-24-invalid cells excluded. | Decided |

| D-53 | 2026-10-10 | **Owner direct: use paper/claude_final and address supplied AI review; run relevant experiments and clarify misunderstandings.** This reopens the D52 experiment list for targeted reviewer follow-ups. Preserve the main frozen acceptance protocol and all old artifacts. Initial operator implementation: matched longer greedy evaluations through existing frozen-harness flags, capacity-matched decoder adaptation, census/provenance and timing-CI documentation, EDA implementation feasibility audit. Sampling or new instrumentation must be separately labeled supplementary and cannot replace frozen headline cells. No change to method, gates or decision thresholds. | Decided |
| D-54 | 2026-10-10 | **Owner direct (~04:00): triage two AI reviews of paper/claude_final and run experiments that can strengthen the story** (claude-ops plan: reports/REV2-plan-20261010.md). Reopens the run list for: matched-capacity interface-vs-decoder at 16k with 3 seeds on both targets (E8); MATH-500 completion (E14); Qwen3-family ReFit at 16k with timing (E12); long-trace repair data (E9); wall-clock on MATH and 8k reasoning (E10); batch 16/32 timing (E11); whole-drafter LoRA baseline (E17); scratch drafter on 64k (E13); training memory/time profile (E16); optional draft-vocabulary re-selection (E15) and tree-drafting feasibility (E18); CPU analyses A1–A10. Frozen harness/engine unchanged; supplementary protocols labelled; results reported in full. The owner selects which results enter the paper. Deadlines: P0 Sat 20:00 ET, P1 Sun 08:00, P2 Sun 12:00. | Decided |
| D-55 | 2026-10-10 | **Owner direct (~13:40): make the submission as strong as possible; position against prior work and state novelty; a third AI review informs but does not dictate.** claude-ops plan reports/REV3-plan-20261010.md: Nemotron reasoning-mode evaluation and repair (X1), training-free linear feature alignment (X2), n=128 batch-1 timing (X4), DFlash at 16k (X5), long-budget reasoning-prompt repair (X3), parent-supervision control at 16k (X8), census statistics and supplementary package (X6). P0 by Sun 08:00 ET, P1 by Sun 14:00. Writing: census reframed around extent of off-policy post-training (focused SPEED-128 cohort); text/feature/policy decomposition stated plainly; related work categorized with explicit novelty statements. | Decided |
| D-56 | 2026-10-11 | **Owner direct (~02:25): remove every release promise from the paper; run all remaining experiments we want.** claude-ops plan reports/REV4-plan-20261011.md: P0 (Sun 14:00 ET) Y1 EAGLE b1 n=128 precision timing, Y2 DFlash MATH-500 timing, Y3a Nemotron thinking-on evaluation; P1 (Mon 02:00) Y3b thinking-on repair, Y4 DFlash on R1-0528-Qwen3 (z-lab/Qwen3-8B-DFlash-b16), Y5 DFlash Nemotron seeds 1-2, Y6 official 0.5k/64k scaling points, Y7 parent-supervision control at 16k, Y8 training-free linear alignment, Y9 census statistics (no supplementary package); P2 (Mon 10:00) Y10 math-domain long-budget data. Paper: census appendix release clause removed (paper/claude_final). | Decided |
| D-57 | 2026-10-12 | **Owner direct (~14:50): add a single bold line at the end of the abstract stating that the codebase will be released upon publication.** Supersedes D-56's no-release-promise rule for this one statement only; no other release statements added. paper/claude_final abstract kept at 198 words (ACL <=200). | Decided |
| D-58 | 2026-11-24 | **Owner direct: execute the supplied ARR rebuttal E1–E10 handoff, prioritize it over own competing jobs, and raise E2 to40A40GPU-hours (approved15:36ET).** Use the existing frozen acceptance protocol; new outputs under rebuttal/. All results, including nulls, remain reported. This changes the E2 compute allowance, not its data/recipe/selection criteria. [status](rebuttal/STATUS.md); [approval](rebuttal/budget_control_20261124/owner_approval_40gpuh.json). | Decided |

| D-59 | 2026-11-24 | **Owner direct, approved17:04ET: raise rebuttal E5 to120 A40 GPU-hours to finish the distilled1B training/selection/acceptance/timing comparison.** Supersedes the handoff12GPUh budget plus25% allowance for E5 only. Same fixed held-out selection, frozen acceptance and three-process timing protocol; all outcomes reported. Live guard updated without interrupting workers. [receipt](rebuttal/E5_budget_20261124/approval-120.json); [journal](rebuttal/JOURNAL.md). | Decided |

| D-60 | 2026-11-25 | **Owner direct, after the budget-stop/results update: "Go ahead and finish whatever else needs to run".** Authorizes completing the remaining rebuttal work, including the12E5 R1b1 timing retries identified as budget-blocked. Operator sets a bounded E5 guard of150A40GPUh (estimated18–22additional, not an owner-specified numeric cap); unchanged recipes/selection, new immutable retry dirs, all prior costs counted. Continue remaining E3a/P1 work under their existing limits. [journal](rebuttal/JOURNAL.md). | Decided |
| D-61 | 2026-11-26 | **Owner-approved planner update:** E4c matched-capacity2x2(15GPUh), timing-divergence audit before E5use(dueNov27noon), finishE3 andCPUreport additions; E8-liteR1only12GPUh afterP0running/idleGPU. DropE6/E7/E9,EDAnative20ep,EDAseed2; noSGLang. Nov28EODdeadline, no paper/posting. [exact scope](rebuttal/PLANNER-UPDATE-20261126.md). | Decided |
| D-62 | 2026-11-26 | **Owner accelerates necessary rebuttal results to Friday Nov27 noon ET.** Prioritize pending D-61 P0 checks and completed-export evaluations; preserve recipes, budgets, run identities and existing scratch stop. Conditional E8-lite remains subordinate. Live ETAs and deadline risk in [ETA report](rebuttal/ETA-20261126.md); no permission to report incomplete results. | Decided |

---

## 14. References

### 14.1 Implementation

- vLLM LoRA × speculative decoding status: https://github.com/vllm-project/vllm/pull/55628
- Speculators, DFlash: https://docs.vllm.ai/projects/speculators/en/latest/user_guide/algorithms/dflash/
- Speculators, training DFlash: https://docs.vllm.ai/projects/speculators/en/stable/user_guide/tutorials/train_dflash_online/
- EAGLE repository: https://github.com/SafeAILab/EAGLE
- EAGLE 3.1 in vLLM: https://vllm.ai/blog/2026-05-26-eagle-3-1
- SpecForge SpecBundle EAGLE-3 for Llama-3.1-8B: https://huggingface.co/lmsys/SGLang-EAGLE3-Llama-3.1-8B-Instruct-SpecForge
- ARR call for papers: https://aclrollingreview.org/cfp · ARR dates: https://aclrollingreview.org/dates · NAACL 2027 call: https://2027.naacl.org/calls/main_conference_papers/

### 14.2 Papers for the writing phase

Give these to whoever drafts related work. Verify every citation and number
against its source before it enters the paper.

- Drafters and robustness: DFlash (https://arxiv.org/html/2602.06036v2); DSpark (https://arxiv.org/abs/2607.05147); Osprey (https://arxiv.org/abs/2609.09338); EAGLE 3.1 (blog above); Attention Drift (arXiv:2605.09992); KVShot (https://arxiv.org/pdf/2604.26412); SPEED-Bench (https://icml.cc/virtual/2026/poster/64011)
- Derivatives and adaptation: Hong et al., domain draft models (arXiv:2503.07807); EDA (https://arxiv.org/html/2603.09527); FlexSpec (https://arxiv.org/abs/2601.00644); OmniDraft (https://arxiv.org/html/2507.02659v1); Quantize the Target (https://arxiv.org/pdf/2607.04244); Draft-OPD (https://arxiv.org/pdf/2605.29343)
- Online and RL: Aurora (ICML 2026); OnlineSpec (ICML 2026); Test-Time Speculation (arXiv:2605.09329); DVI (https://arxiv.org/pdf/2510.05421); ReSpec (MLSys 2026); GrowMTP (https://arxiv.org/html/2609.16648v1); Online Draft Co-Training (https://arxiv.org/abs/2609.07108)
- Deltas and composition: Delta-KD (https://arxiv.org/abs/2509.14526v1); OPD² (https://huggingface.co/papers/2607.15161.md); Emulated fine-tuning (ICLR 2024); proxy-tuning (https://arxiv.org/abs/2401.08565v2); task arithmetic (arXiv:2212.04089); LoraHub (https://arxiv.org/pdf/2307.13269); ExPO (https://arxiv.org/abs/2404.16792v5)
- Systems and evaluation: Performance or Illusion? (MLSys 2026); S-LoRA (https://arxiv.org/pdf/2311.03285); SD² (AAAI 2026); LongSpec (ACL 2026); SpecExtend (Findings of ACL 2026)

### 14.3 Background

The full research proposal and literature grounding live in the owner's
"FollowSpec proposal" document; the Spec-TLM archive (`00_START_HERE.md`,
`02_METHODS_AND_PROTOCOLS.md`, `03_ALL_EXPERIMENTS.md`) holds the prior
evidence and protocols.

### D-46 implementation addendum — owner direct, 2026-10-08T03:44:27.255649-04:00

Owner approved full affine calibration as an HF diagnostic and RMS-only calibration for frozen-harness evaluation. Exact mean shifting cannot be represented by the frozen bias-free EAGLE-3 fc. This preserves the frozen engine and distinguishes the two treatments. Recorded by codex-1.
