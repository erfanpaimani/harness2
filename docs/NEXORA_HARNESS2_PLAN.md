# NEXORA AI × Harness² — Safe Integration Plan

**NEXORA agent profile:** [Open the eight-component operating profile](NEXORA_AGENT_PROFILE.md). It defines the proposed system prompt, guardrails, memory policy, tool guidance, six departments, skills, scripts, plugins, task protocol, and evaluation rubric. It is a reviewed starter specification, not yet loaded into a live Harness² runtime.

This repository contains Google's Harness² research framework. The verified GitHub Actions demo proves that the package installs and its deterministic recursion workflow completes. It does **not** yet provide a live NEXORA agent or a connected model.

## Current verified state

- Python 3.12 environment definition is in `.devcontainer/devcontainer.json`.
- Codespaces post-create setup installs Harness² and runs the local deterministic demo.
- GitHub Actions runs the same demo on relevant pushes.
- Latest verified run: `52455328978` (commit `158a8f441f0c765750c9464395b085b67d10b66d`; 2 tasks completed, 0 failed).
- Artifact: `harness2-demo-output`.

Latest verified workflow artifact: [harness2-demo-output](https://github.com/erfanpaimani/harness2/actions/runs/52455328978/artifacts/18116189785) (artifact ID `18116189785`). The workflow installation, demo execution, and artifact upload steps all completed successfully.

## NEXORA operating principles

Harness² experiments must follow these boundaries:

1. Erfan is the final approver for publishing, spending, contacting customers, changing accounts, or making external commitments.
2. Default to free/local deterministic tests. Do not start model-backed runs until the owner configures an authorized model endpoint and understands its billing.
3. Never commit API keys, OAuth tokens, service-account JSON, cookies, or private credentials. Keep secrets in the runtime's secret manager or an untracked local `.env`.
4. Start with one small, reversible task. Record the baseline, candidate harness, execution evidence, and final comparison.
5. Adopt a proposed change only when evidence shows a repeatable improvement without violating guardrails. Keep a rollback copy.
6. Do not claim a benchmark score or improvement unless the benchmark's own judge/report workflow completed successfully.

## Suggested NEXORA evaluation lanes

Use separate task sets and reports rather than mixing unrelated work:

- Research & intelligence: source quality, recency, factuality, uncertainty, and citation coverage.
- Scriptwriting & story development: brief adherence, hook strength, dialogue quality, continuity, and originality.
- Video production: prompt completeness, shot continuity, lip-sync requirements, and production feasibility.
- Marketing & social media: audience fit, platform-format compliance, CTA clarity, and claims substantiation.
- Business development & monetization: offer clarity, unit economics, and risk disclosure; no outreach or spending without approval.
- Analytics & quality control: reproducibility, regression checks, and evidence-backed recommendations.

These are proposed evaluation criteria, not preconfigured Harness² benchmark domains.

## Model-backed activation prerequisites

The local demo does not need credentials. A real Harness² benchmark/refinement run does. The upstream setup guide currently documents Vertex AI configuration:

- `GOOGLE_CLOUD_PROJECT`
- `GOOGLE_CLOUD_LOCATION` (defaults to `global`)
- `HARNESS2_SOLVER_MODEL` (OpenCode `provider/model` syntax)
- `HARNESS2_JUDGE_MODEL` (bare model ID)
- optional `HARNESS2_IMPROVER_MODEL`

Authentication must be configured in the runtime with Google Cloud Application Default Credentials. Do not place credentials in this repository. A model-backed run can incur API charges. The optional Codex bridge also needs its own configured endpoint and API key; it is not enabled by this starter setup.

## Next safe sequence

1. Open or create the Codespace from this repository and let the post-create setup finish.
2. Confirm `runs/demo/demo.json` exists and the terminal reports zero failed tasks.
3. Select an authorized model provider, confirm its pricing and access, then configure credentials privately in the runtime.
4. Run the upstream `harness2-check` for one selected benchmark/substrate before any model calls.
5. Run the smallest possible model-backed experiment (one task, `k=1`), inspect its evidence, then judge/report using matching run settings.
6. Only after a successful controlled experiment, consider expanding the task set.

## Lowest-cost model connection path

A separate guide now documents an optional OpenRouter route using its free-model router through the Codex Responses API, plus a matching JobBench judge endpoint: [NEXORA OpenRouter setup](NEXORA_OPENROUTER_SETUP.md). This avoids requiring a Vertex AI project for the initial experiment, but it still requires the owner to create an OpenRouter account/API key and place that key privately in the Codespace `.env`. The key must never be committed. Free inference is rate-limited and model compatibility must be verified by a one-task smoke test. No paid fallback or credit purchase is part of this plan.

## Important limitation

Harness² is a framework for recursively refining an agent harness; it is not itself a general-purpose always-on agent, a replacement for ChatGPT, or a turnkey NEXORA command center. A separate executor, model endpoint, task adapter, and approval-aware integration are required for live NEXORA operations. This repository does not claim those pieces are connected yet.
