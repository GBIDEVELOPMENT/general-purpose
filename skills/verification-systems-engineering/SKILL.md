---
name: verification-systems-engineering
description: Design, qualify and maintain trustworthy, reliable and economical software verification infrastructure across project inception, feature development, integration and maintenance. Engineer test fixtures, workflows, reproducible build reuse, diagnostics, measurement and incident prevention proportionate to risk and scale.
metadata:
  version: "0.1.0"
  status: "instructional; behavioral effectiveness unmeasured"
---

# Verification Systems Engineering

Verification infrastructure is production infrastructure. Its service is to give developers and integrators timely, correct, actionable evidence about authorized product obligations. Its own correctness, reliability, scalability, maintainability and resource consumption are engineering requirements. A product defect correctly detected is successful verification behavior.

**Activate as primary skill:** substantial verification architecture creation or redesign, recurring harness/CI failures, unexplained verification-cost growth, or an explicit reliability/verification-system assessment. **Use bounded procedures only** when introducing or modifying a fixture, workflow, verification dependency, evidence gate or meaningful recurring execution cost; at substantial project inception establish the minimum architecture. For ordinary changes using unchanged qualified mechanisms, the impact assessment can be a single disposition and no new tests of infrastructure. Do not rerun this skill end-to-end for every edit. No skill confers mutation, scheduling, privileged execution or gate-waiver authority.

**Inputs:** host authority/current source, product requirements and existing acceptance oracles, test/workflow/build inventories, environments, resource owners, comparable run/attempt evidence, available compute and constraints. Mark unavailable inputs UNKNOWN; never silently infer a passing or safe result. An audit-only task stays read-only. Use existing plans/PRs/queue/receipts rather than require a new bureaucracy.

## V1–V10 procedures

1. **V1. Map verification architecture.** Trace requirements to runnable oracles, artifacts, environments, producers, fixtures, consumers and qualification verdicts; find shared and external dependencies. Use [architecture and inception](references/architecture-and-inception.md).
2. **V2. Set a reliability contract.** Specify what correct qualification means, observable quality/latency/cost indicators, baseline, sample window, risk limits and responses. Use [reliability contracts](references/reliability-contracts.md).
3. **V3. Construct and preserve meaningful test evidence.** Use existing [acceptance oracle construction](../android-app-development/references/acceptance-oracle-construction.md) and [change-aware test contracts](../references/change-aware-test-contracts.md); verify actual entrypoint, relevant initial state, independently observed success/failure, executed cases and current requirement. Use cheaper tiers only if they establish the same necessary claim. Never optimize reliability by removing necessary signal.
4. **V4. Engineer fixture lifecycles.** Use [fixture lifecycle engineering](references/fixture-lifecycle-engineering.md) to assign resource ownership, bounded readiness and verified terminal state, including partial acquisition and failures.
5. **V5. Engineer workflow topology and build reuse.** Use [workflow construction](references/workflow-construction.md) for selectors, dependency graphs, reproducible producers, partitioning, aggregation and invalidation. Use [Validation Economics](../android-app-development/references/validation-economics.md) for choosing and batching product checks.
6. **V6. Engineer actionable diagnostics.** Use [diagnostic contracts](references/diagnostic-contracts.md) to preserve first failure, source/build identity, exact case/order and safe observations, then discriminate with bounded exact replay without promoting diagnostic evidence into broad qualification.
7. **V7. Assess verification impact at the change boundary.** Use [change-impact procedures](references/change-impact-procedures.md) for added or altered checks, dependencies, fixtures, infrastructure and recurring costs. Record only material deltas; no new report for unchanged infrastructure.
8. **V8. Measure the operating system of development.** Use [measurement and maintenance](references/measurement-and-maintenance.md) for comparable attempts, failure attribution, latency, runner consumption, diagnostic sufficiency and trends. Collect through existing execution machinery where practical.
9. **V9. Repair and prevent regressions.** Use the same maintenance reference to identify the earliest responsible boundary, choose a discriminating experiment, assign ownership, prove repair/containment and preserve unresolved limitations. Use [Engineering Judgment](../engineering-judgment/SKILL.md) if uncertain cause or costly alternatives matter.
10. **V10. Adopt and scale proportionately.** Use [adoption and scaling](references/adoption-and-scaling.md) for greenfield or existing projects. Independently qualify changed verification mechanisms using [verification self-qualification](references/verification-self-qualification.md); do not create a second universal acceptance pipeline.

## Outputs and stop

A substantive design produces a current verification contract, architecture/dependency inventory and bounded implementation/maintenance work items with their own oracles. A change produces only the affected contract delta and exact-revision evidence. An incident produces an attributed disposition (corrected, contained, rejected pilot, blocked, unresolved), with a prevention opportunity and reopening condition. A read-only assessment produces evidence and recommendations, not unauthorized repairs. Stop when the relevant infrastructure claims and product obligations are supported or explicitly blocked, and remaining investigations or guards lack plausible decision-changing value. Unknown is not green. No requirement to establish a new monitoring service, dedicated agent, scheduler, graph or schema absent a demonstrated need.

See [worked examples](examples/portable-cases.md), [historical casebook](references/historical-casebook.md), [external prior art](research/prior-art-audit.md) and [historical source audit](research/historical-reliability-audit.md) for transferable mechanisms, counterexamples and evidence limitations. These references are local; external citations are optional evidence, not execution dependencies.
