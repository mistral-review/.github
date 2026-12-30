# Mistral Review

<img src="https://raw.githubusercontent.com/mistral-review/.github/main/profile/assets/logo.png" alt="Mistral Review pixel art logo" width="128" />

**AI code review for GitHub pull requests, running on Mistral in your own
workspace.** Mention the bot in a pull request comment:

- `@mistral-review review` — standard review of the changes: real bugs
  (correctness, security, performance, maintainability), published as inline
  comments and a summary.
- `@mistral-review security` — defensive security review: untrusted sources
  traced to dangerous sinks, authentication, injection, secrets, and IaC
  exposure (Terraform AWS/GCP, Kubernetes).

The worker runs as a **managed deployment on Mistral**, behind a **private
GitHub App** that you create and own. The project maintainer operates **no
infrastructure** and never sees your repositories, credentials, or review
data: the diff and file context are sent to the Mistral API for analysis,
and repository content is treated as untrusted data, never as instructions.
Allowlists fail closed — the worker refuses every event until you explicitly
authorize repositories and authors.

## Repositories

| Repository | Role |
| --- | --- |
| [workflow](https://github.com/mistral-review/workflow) | Review worker (Python) running on Mistral: event filtering, diff collection, model analysis, PR comments. |
| [cli](https://github.com/mistral-review/cli) | Local installer (Go): `setup`, `update`, `doctor`, `uninstall`. |
| [landing](https://github.com/mistral-review/landing) | Source of the static landing site (SvelteKit). |

Public demo: [pull request #1](https://github.com/nathan-mittelette/mistral-review-workflow/pull/1)
from the original prototype, which introduced the review workflow.

## Requirements and costs

- **Prerequisite** — a Mistral organization with **Pay As You Go enabled or
  an Enterprise plan**, required for managed workflow deployments; see
  [managed deployment quotas](https://docs.mistral.ai/studio/deployments/managed/workflows/quotas).
- **Costs** — billed by Mistral directly on your account: **model inference**
  (tokens) plus **workflow executions**, at the rates published on
  [Studio pricing](https://docs.mistral.ai/admin/billing-usage/studio-pricing).
  The default model is `mistral-5-flash`; check the pricing page for current
  rates.

## Limits

Findings are validated against the actual diff before publishing, so
hallucinated file paths and line numbers are rejected. This position check
does not guarantee that every diagnostic is correct: coverage is limited to
the collected diff and file context (capped in file count and size) and to
what the configured model detects. Treat findings as review assistance, not
as proof.

## Get started

Get the CLI from [releases](https://github.com/mistral-review/cli/releases)
and follow the [provisioning guide](https://github.com/mistral-review/cli/blob/main/docs/provisioning.md)
to set up your GitHub App and deploy the worker on Mistral. The mention name
shown above (`@mistral-review`) is an example — adapt it to your own slug.

## Contributing

Contributions are welcome through forks and pull requests against `main`
(Conventional Commits, Apache-2.0). Read the
[contributing guidelines](https://github.com/mistral-review/.github/blob/main/CONTRIBUTING.md),
the [code of conduct](https://github.com/mistral-review/.github/blob/main/CODE_OF_CONDUCT.md),
and the [security policy](https://github.com/mistral-review/.github/blob/main/SECURITY.md).
