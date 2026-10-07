# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

Primary: embedded software developers and code reviewers on automotive ECU teams, reviewing and debugging C
code as part of daily work. Supporting roles named by the case study: technical leads, cybersecurity engineers,
CI/CD administrators and quality managers.

The product must also be demo-ready: it is presented live (10 minutes) by its student author to faculty evaluators
who may not be automotive specialists, so every screen must be followable by an informed non-expert without a
narrator.

## Product Purpose

A locally hosted assistant that helps engineers understand code, interpret compiler and static-analysis output,
find candidate defects with root causes, explain coding rules and draft fixes, producing structured findings that
a human accepts or rejects. Success: faster, more consistent reviews with every finding traceable to evidence,
and no source code ever leaving the machine.

## Positioning

Everything runs on the engineer's own computer (local model, local index, loopback-only services), so it can be
used on confidential code where public AI tools are prohibited. Deterministic static-analysis tools and the AI
cross-check each other; agreement is shown as high confidence. A suggested fix only counts after it builds,
clears a re-scan and passes unit tests in a sandbox, and a human still decides.

## Operating Context

- Workflow: sign in → review a file (tools, AI, or both) → decide on each finding (accept, reject, check a fix)
  → export approved findings for the team's workflow system. Side tasks: ask questions about the code; paste a
  build log to have warnings explained.
- Roles: developer (sees only assigned modules) and reviewer (sees everything, runs fix checks, reads the
  activity log). Demo accounts: dev1 / dev1pass, lead1 / lead1pass.
- Environment: macOS laptop, often fully offline for the demo; local Ollama model makes AI steps take tens of
  seconds to minutes per file.
- Assessment context: TechPulse FY-26 Applied AI/ML, Case Study 4, evaluated on a live demo, technical report and
  video.

## Capabilities and Constraints

- Capabilities: repository-aware code Q&A with citations; function/module summaries; compiler-warning and log
  explanation; detection of null-pointer, out-of-bounds, resource-leak, invalid-state, integer-overflow,
  uninitialised-variable, insecure-API and coding-rule (MISRA-style) issues; structured findings with evidence,
  rule, confidence and status; sandboxed fix validation; export; audit log; plain-English glossary.
- Constraints: no external transmission of code; no paid services; human approval for every consequential output;
  AI output is a draft, never auto-accepted. Stack is fixed: FastAPI backend, Streamlit UI.
- Terminology: finding, status (open / accepted / rejected / fixed), confidence (High / Medium / Low), source
  (tool / AI / both), rule (ECU-R01…R30), fix check.

## Brand Commitments

No third-party branding: no Tata Technologies, Amrita or TechPulse names, logos or colours in the product. The
product has its own neutral identity; author and university appear only in the report and declarations.

## Evidence on Hand

- All data is synthetic: `data/ecu_src/` (10 C modules, 25 planted defects), `data/ground_truth.json`,
  `data/guidelines/coding_guideline.md`, `data/history/approved_findings.json`, `data/logs/`.
- Measured results live in `eval/results/results.md`; do not quote numbers that are not in that file.
- No real users, customers, testimonials or production deployments exist; never fabricate them.

## Product Principles

1. Evidence before assertion: every finding and answer shows where it came from.
2. The human decides: the interface never implies the AI's output is final.
3. Explain, don't assume: a non-specialist can understand each screen and term.
4. Local and private by default, and visibly so.
5. Honest limits: show misses, false alarms and readiness problems plainly.

## Accessibility & Inclusion

WCAG 2.1 AA: text contrast ≥ 4.5:1, full keyboard operation with visible focus, readable text sizes, and status
never conveyed by colour alone (always paired with a text label).
