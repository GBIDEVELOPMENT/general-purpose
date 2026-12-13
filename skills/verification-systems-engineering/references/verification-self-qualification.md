# Independent verification of the verification system

**Trigger:** new or modified consequential selector, fixture, runner, cache/artifact, diagnostic, retry, aggregation or verdict logic. **Skip:** unchanged qualified infrastructure used by a routine test. **Inputs:** claimed behavior, plausible failure mechanisms, controlled disposable test inputs and current authority. **Output:** smallest independent positive/negative witnesses for changed behavior, normal affected gate receipt where needed.

Translate the infrastructure claim into a given/when/then contract with an independent oracle: observe actual selection, resource status, artifact digest, executed case identities, failed child outcome or original first failure. Do not use the mechanism's own successful exit as sole oracle. Inject a representative known fault into a disposable fixture or synthetic record, never mutate real external systems or expose secrets. Run cheap deterministic controls before expensive actual execution. Choose only applicable rows:

| Mechanism | Positive | Negative / independent observation |
|---|---|---|
| Selector and trigger | Known affected path activates gate | rename old/new, shared dependency, unknown inventory; missing trigger cannot yield green |
| Artifact and cache | matching approved inputs consumed; verify actual bytes | wrong variant/source/attempt, absent producer, corrupt or stale input rejected |
| Fixture | healthy acquisition and terminal state | intentional assertion/partial setup failure and leak observable at owner |
| Case runner | known exact case reaches assertion | zero, skipped-required, unexpected or wrong case cannot qualify |
| Diagnostics | correct safe stage, case and original error | injected error, collector failure/timeout, unsafe field redaction, primary failure preserved |
| Partition/aggregate | expected complete identity union | duplicate, missing, cancelled, failed or stale child cannot qualify |
| Retry and timeouts | allowed bounded retry recorded, progress observed | persistent fail stays fail, cancellation cleans/isolates state, retry cannot erase original |
| Latency optimization | comparable actual obligations and receipts | lost evidence or changed trust boundary rejects candidate regardless of time saved |

Use mock/synthetic tests for deterministic logic, but actual runtime or provider behavior needs representative real execution when material. Include original gate and required constraints, validate exact integrated revision. Preserve result and unresolved boundary; a rejected candidate is acceptable. Stop at independently observed consequential behaviors; no recursive tests of every test helper or generic duplication for unchanged routes. Avoid creating guard mechanisms whose maintenance cost exceeds demonstrated harm; document simple framework reuse.
