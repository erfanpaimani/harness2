# NEXORA model connection — OpenRouter free tier

This is the lowest-cost first connection path investigated for the NEXORA Harness² fork. It uses OpenRouter's OpenAI-compatible Responses API for the Codex executor and its OpenAI-compatible API endpoint for the JobBench judge.

## What this enables

- A real model-backed executor can be tested through Harness²'s Codex substrate.
- The judge can be routed through the same provider endpoint.
- The OpenRouter `openrouter/free` router selects an available free model; the selected model can change over time.
- No Vertex AI project or Google Cloud billing setup is needed for this route.

This is a provider integration path, not proof that the agent is already connected. It must pass the repository's own preflight checks and a one-task smoke test before it is treated as active.

## Cost and limits

OpenRouter currently lists free model inference at $0. Free model variants are rate-limited; the free tier currently allows 50 API requests per day and 20 requests per minute. Limits and model availability can change. Do not buy credits or enable paid fallback routes for this setup. Keep the provider restricted to free models.

References:
- https://openrouter.ai/collections/free-models/
- https://openrouter.ai/openrouter/free/
- https://openrouter.ai/docs/faq
- https://openrouter.ai/docs/quickstart

## Private configuration

1. Create/sign in to an OpenRouter account: https://openrouter.ai/
2. Create an API key from the account's API Keys page.
3. Do not paste the key into ChatGPT, GitHub source files, commits, screenshots, or issue comments.

### Recommended on iPhone: GitHub Codespaces secrets (no terminal paste)

GitHub can inject account-level Codespaces secrets as environment variables. On GitHub, open **Settings → Code, planning, and automation → Codespaces → New secret**. Add the following eight secrets, and for each select repository access for `erfanpaimani/harness2`:

| Secret name | Value |
|---|---|
| `OPENROUTER_API_KEY` | Your private OpenRouter API key (used by the OpenCode improver) |
| `HARNESS2_SOLVER_MODEL` | `openrouter/openrouter/free` |
| `HARNESS2_CODEX_BASE_URL` | `https://openrouter.ai/api/v1` |
| `HARNESS2_CODEX_API_KEY` | The same private OpenRouter API key |
| `HARNESS2_CODEX_MODEL` | `openrouter/free` |
| `HARNESS2_JUDGE_BASE_URL` | `https://openrouter.ai/api/v1` |
| `HARNESS2_JUDGE_API_KEY` | The same private OpenRouter API key |
| `HARNESS2_JUDGE_MODEL` | `openrouter/free` |

After adding the secrets, stop and restart the Codespace so the new values are injected. This is the preferred method because it avoids pasting the API key into the terminal. GitHub's official instructions: https://docs.github.com/en/codespaces/managing-your-codespaces/managing-your-account-specific-secrets-for-github-codespaces

### Alternative: private `.env` file

If you prefer, in the Codespace terminal create or edit the untracked `.env` file in the repository root and add:

```dotenv
OPENROUTER_API_KEY=PASTE_YOUR_PRIVATE_KEY_HERE
HARNESS2_SOLVER_MODEL=openrouter/openrouter/free

HARNESS2_CODEX_BASE_URL=https://openrouter.ai/api/v1
HARNESS2_CODEX_API_KEY=PASTE_YOUR_PRIVATE_KEY_HERE
HARNESS2_CODEX_MODEL=openrouter/free

HARNESS2_JUDGE_BASE_URL=https://openrouter.ai/api/v1
HARNESS2_JUDGE_API_KEY=PASTE_YOUR_PRIVATE_KEY_HERE
HARNESS2_JUDGE_MODEL=openrouter/free
```

Use the same private key in all three key settings. `HARNESS2_IMPROVER_MODEL` is optional and defaults to `HARNESS2_SOLVER_MODEL`. Replace the placeholder only inside the Codespace. The `.env` file must remain untracked and must never be committed.

## Install and test

After private configuration, from the repository root:

```bash
uv pip install -e '.[render]'
harness2-setup jb --substrate cx
harness2-check --bench jb --substrate cx
```

If preflight passes, run only one task with recursion budget 1:

```bash
harness2 --bench jb --substrate cx --k 1 --mode parallel --max-tasks 1
```

Then judge/report using the same benchmark, substrate, task selection, `--k`, mode, and seed:

```bash
harness2-judge --bench jb --substrate cx --k 1 --mode parallel --max-tasks 1
harness2-report --bench jb --substrate cx --k 1 --mode parallel --max-tasks 1
```

The OpenRouter free router may select a model that is temporarily unavailable or incompatible with a particular Codex feature. If the smoke test fails, inspect the exact error and choose a currently listed free model that supports the Responses API and tool calling. Do not switch to a paid model or enable paid fallbacks.

## Important boundaries

- Harness²'s Codex executor runs with its sandbox disabled according to the upstream setup guide. Do not use this experiment on sensitive files or accounts.
- Start with one disposable test task. Do not connect Instagram, payment, email, or customer accounts during this smoke test.
- This is not an always-on service. Codespaces must be running for interactive execution, and free provider limits apply.
- No external publishing, spending, outreach, account changes, or commitments are authorized by this setup.
- A successful `harness2-check` only confirms configuration/preflight; the model-backed smoke test must also complete before reporting the connection as working.
