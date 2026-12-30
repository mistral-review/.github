# Contributing

Thanks for your interest in contributing to the Mistral Review
organization repository. This repository holds the organization profile
(`profile/README.md`, shown on the org page once merged to `main`) and the
default governance files shared by the `mistral-review` repositories.

## Workflow

1. Fork the repository and create a branch from `main`.
2. Make your change. Keep it focused: one concern per pull request.
3. Run the checks below and make sure they pass.
4. Open a pull request from your fork against `main`.

By contributing, you agree that your contributions are distributed under
the project's [Apache-2.0 license](LICENSE).

## Checks to run before opening a PR

```bash
python3 tools/check_links.py   # relative links, profile paths, asset references
```

The same check runs in read-only CI on every pull request
(`.github/workflows/ci.yml`). It uses only the Python standard library and
needs no network access.

## Content rules

- All content is in English.
- Never link to a site, package, or release that is not publicly available
  yet. The project is prerelease: state that explicitly instead of
  promising an unavailable download.
- Images referenced from `profile/README.md` must be committed in this
  repository under `profile/assets/` and referenced with an absolute
  `raw.githubusercontent.com` URL pinned to `main`: relative paths do not
  render reliably on the organization page.
- Never commit secrets or credentials, not even realistic-looking
  placeholders.

## Commit messages

Follow Conventional Commits: `<type>(<scope>): <description>` with a type
such as `feat`, `fix`, `refactor`, `docs`, `test`, or `chore`.

## Code of conduct

This project follows the [Code of Conduct](CODE_OF_CONDUCT.md).
