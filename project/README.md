# Project Records & Decision Logs

These documents record project requirements, architectural decisions, operational benchmarks, and online experiment design—answering not just *how* the system was built, but whether a store should invest in it. Keep entries concise and evidence-backed.

> **Note:** Business scenario figures (26,000 products, ~150 new/week, 40,000 daily visitors, two engineers) belong to a fictional store created for system-design framing.

| File | Scope | Introduced |
|---|---|---|
| [`01_goals.md`](01_goals.md) | Problem framing, testable requirements, success metrics, constraints, risks | Week 1 |
| [`02_decision_log.md`](02_decision_log.md) | Architecture Decision Records (chosen option, rejected alternatives, rationale) | Weekly |
| [`03_speed_and_cost.md`](03_speed_and_cost.md) | Measured API latency, container footprint, and unit cost estimates | Week 4 |
| [`04_ab_test_design.md`](04_ab_test_design.md) | Online A/B experiment design (metrics, guardrails, sizing, risks) | Week 6 |
| [`06_weekly_record.md`](06_weekly_record.md) | Weekly verification log and sign-off evidence | Weekly |

`[[...]]` denotes template placeholders to populate during execution. The final go/no-go verdict on the AI layer lives alongside the experimental results in [`notes/ai/report.md`](../notes/ai/report.md).
