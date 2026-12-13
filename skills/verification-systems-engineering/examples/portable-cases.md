# Worked decision cases (illustrative, not additional requirements)

| Situation | Appropriate engineering response | Independent check / rejection |
|---|---|---|
| Small utility adds deterministic parser case | Existing runner and pinned dependencies; no new metric or workflow | Original unit assertion + negative input; no fixture ownership beyond existing framework |
| CLI adds temporary output files and worker | Unique test directory; register cleanup after creation; join worker before deleting | Intentional failure after start still releases worker and owned directory; keep primary failure |
| Service adds integration test with real DB | Per-case transaction only if behavior never needs independent committed visibility; otherwise namespace and explicit teardown | Concurrent tests cannot observe other's rows; cancellation and real committed readback preserved |
| Installed app uses actual picker and Activity recreation | Observe OS ownership/current root and action readiness, act once, read independent state; preserve process lifetime required by test | Clean/ordered replay; held readiness negative; no generic focus prerequisite where observation does not require it; no replayed clicks |
| Native desktop release has compiler, installer and portable package variants | Verify distinct variant/signing/toolchain requirements; reuse producer only for matching artifact consumers | Wrong variant or stale package rejected, actual install/run proves selected claim |
| Existing repository with duplicate builds | Measure real build and transfer overhead; compare full input identities and consumer witnesses | Verified immutable producer and negative mismatch control, normal affected gate; reject if transfer/queue overhead outweighs benefit |
| Broad green suite omitted required class | Treat as evidence-integrity defect regardless of availability score | Expected/observed identity reconciliation rejects missing required case |
| Intermittent red could be real product race | Preserve first red, discriminate actual state, fixture and product cause before changing assertion | Negative reproduction does not prove fix; never mark flaky merely because a retry passes |
| Proposed new 10-minute full check duplicates existing exact oracle | Retain cheaper existing check unless independent integration risk requires broader evidence | Trace claims and compare runtime reach; no redundant full cycle by default |
| Reliability pilot demonstrates no speed improvement | Reject pilot; keep baseline with preserved evidence | Same claims and comparable resource costs documented |
