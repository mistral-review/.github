# Mistral Review

<img src="https://raw.githubusercontent.com/mistral-review/.github/main/profile/assets/logo.png" alt="Mistral Review pixel art logo" width="128" />

**Self-hosted AI code review for GitHub pull requests.** The worker runs on
*your own* GitHub account and Mistral workspace: you create and own the
private GitHub App, the credentials, and the deployment.

## Repositories

| Repository | Role |
| --- | --- |
| [workflow](https://github.com/mistral-review/workflow) | Review worker (Python) deployed on Mistral Apps: event filtering, diff collection, model analysis, PR comments. |
| [cli](https://github.com/mistral-review/cli) | Local installer (Go): `setup`, `update`, `doctor`, `uninstall`. |
| [landing](https://github.com/mistral-review/landing) | Source of the static landing site (SvelteKit); the site itself is not published yet. |

Public demo: [pull request #1](https://github.com/nathan-mittelette/mistral-review-workflow/pull/1)
in the author's fork, which introduced the review workflow.

## Two review modes

- **Pull request review** — real bugs introduced by the PR (correctness,
  security, performance, maintainability), published as inline comments and
  a summary.
- **Static security review** — defensive review of the changes: untrusted
  sources traced to dangerous sinks, authentication, injection, secrets,
  and IaC exposure (Terraform AWS/GCP, Kubernetes).

Every finding is validated against the actual diff before publishing;
hallucinated file paths and line numbers are rejected.

## Your accounts, your data, your costs

- **GitHub** — a private GitHub App that you create and own. The maintainer
  never sees your repositories, credentials, or review data.
- **Data** — the PR diff and file context are sent to the **Mistral API**
  for analysis: Mistral is the AI processor, not the repository
  maintainer. Repository content is treated as untrusted data, never as
  instructions.
- **Costs** — the worker runs on your own Mistral workspace and needs
  sufficient inference quota for the configured model (`mistral-5-flash`
  by default). Usage is billed by Mistral directly on your account.
- **Safe defaults** — allowlists fail closed: the worker refuses every
  event until you explicitly authorize repositories and authors.

## Status: prerelease

No release, package, or site is published yet, and this profile links
nothing that is not publicly available. Active development happens on
feature branches and in the author's fork; the demo pull request above
documents the workflow implementation.

## Contributing

Contributions are welcome through forks and pull requests against `main`
(Conventional Commits, Apache-2.0). Read the
[contributing guidelines](https://github.com/mistral-review/.github/blob/main/CONTRIBUTING.md),
the [code of conduct](https://github.com/mistral-review/.github/blob/main/CODE_OF_CONDUCT.md),
and the [security policy](https://github.com/mistral-review/.github/blob/main/SECURITY.md).
