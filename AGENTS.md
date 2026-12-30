# AGENTS.md

Organization repository `github.com/mistral-review/.github`. It holds the
Mistral Review organization profile (`profile/README.md`, rendered on the
org page once merged to `main`) and the default governance files
(`LICENSE`, `SECURITY.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`) for the
`mistral-review` organization. No executable code lives here.

## Commands

- `python3 tools/check_links.py`: verify relative Markdown links, profile
  paths, and asset references. This is the command CI runs; run it before
  calling a change done.

## Repository layout

- `profile/README.md`: the organization profile shown on
  github.com/mistral-review after merge to `main`.
- `profile/assets/`: images referenced by the profile (pixel art logo:
  original SVG plus rendered PNG).
- `tools/check_links.py`: standard-library-only link and path checker used
  by CI. Offline and read-only.
- `.github/workflows/ci.yml`: read-only CI (`permissions: contents: read`,
  action pinned to a full commit SHA) running the link check on pushes to
  `main` and on pull requests. No workflow in this repository writes,
  publishes, tags, releases, or deploys anything.
- `.github/CODEOWNERS`: global ownership by the maintainer.
- Root governance files: `LICENSE` (Apache-2.0), `SECURITY.md`,
  `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`.

## Rules

- All content is in English.
- Never commit secrets or credentials, not even realistic-looking
  placeholders.
- Governance files and the profile are maintainer-managed; propose changes
  through a pull request, and see [CONTRIBUTING.md](CONTRIBUTING.md) for
  the checks to run.
- Never link to a site, package, or release that is not publicly available
  yet; the project is prerelease and says so explicitly.
- Images in `profile/README.md` use absolute `raw.githubusercontent.com`
  URLs pinned to `main` (relative paths do not render reliably on the org
  page); the files themselves are committed under `profile/assets/`.
- Do not add workflows that write, publish, tag, release, or deploy. CI is
  read-only.
