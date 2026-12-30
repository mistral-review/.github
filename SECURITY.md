# Security Policy

## Supported versions

Security fixes land on the `main` branch. This repository contains the
organization profile and the shared governance files only: no executable
code, no credentials, and no deployed service.

## Reporting a vulnerability

Report security issues privately through **GitHub Private Vulnerability
Reporting**:

<https://github.com/mistral-review/.github/security/advisories/new>

This opens a private advisory visible only to you and the maintainers.
**Do not** report vulnerabilities in public issues, discussions, or pull
requests.

For vulnerabilities in the worker or the CLI, report them in the affected
repository instead: [mistral-review/workflow](https://github.com/mistral-review/workflow)
or [mistral-review/cli](https://github.com/mistral-review/cli).

Note: a repository administrator must enable Private Vulnerability
Reporting in the repository settings for this channel to accept reports.

## What to include

- A description of the issue and its potential impact.
- Steps to reproduce or a proof of concept.
- The affected file and the commit SHA you tested.

## What not to include

- **Never paste real credentials, API keys, tokens, or private keys.** Use
  placeholder values and reproduce with test accounts you own. In
  particular, never share the contents of `~/.mistral-review/credentials.json`.
- Do not include other users' data or code from private repositories.

## Response

This project is maintained on a best-effort basis: there is no guaranteed
response time and no service-level agreement. The maintainers investigate
valid reports and coordinate the fix and its disclosure with you through
the private advisory.
