# scripts

`dedup-lint.py` is the CI guard against player-data duplication (board card openpak/prds#131, phase 10). A console
adapter keeps console ids, credentials and protocol state; a player's name, display name, nickname, email, country,
birthday, language, timezone and Mii live in the account core. The lint reads every `CREATE TABLE`, `ALTER TABLE ... ADD`,
Prisma model and EF Core migration in a repo and fails on an identity-looking column that is not in the repo's
`.dedup-allow`.

Use it from a repo with a 10-line workflow (also runs on pull requests and pushes to the default branch):

```yaml
name: dedup-lint
on:
  pull_request:
  push:
    branches: [main, master]
  workflow_dispatch:
permissions:
  contents: read
jobs:
  lint:
    uses: openpak/.github/.github/workflows/dedup-lint.yml@85e432a8d6b109f5a4ae2a35a953036068ab4175
```

`.dedup-allow` at the repo root: `table.column  # reason`, one per line, the reason is mandatory (game data, a
per-network field, a cache of the core that is watched by `openpak-dedup-check`). Locally: `python3 scripts/dedup-lint.py <repo>`;
self-test: `scripts/tests/dedup-lint-test.sh`.

## Documentation impact

Call `openpak/.github/.github/workflows/docs-impact.yml@e0d04df07a3aba9f474376513a9b434e176388c1` from a job with
read-only contents access on branch pushes and pull requests (include the edited event).
The checker passes optional GitHub authorization headers to curl on standard input.
The workflow reads the event and Git history without running contributor code.
See [documentation review](https://docs.openpak.org/contributors/conventions/#documentation-review).
Test with `PYTHONPATH=scripts python3 -m unittest discover -s scripts/tests -p test_docs_gate.py`.
When changing the checker, pin the workflow's tools checkout to the tested checker commit
and publish a new immutable workflow tag.

## Secret checks

Call the reusable `.github/workflows/secret-check.yml` workflow by full commit SHA
on branch pushes and pull requests with read-only contents permission. It checks
outgoing changes with a digest-verified Gitleaks release. It does not publish
scanner output. Review failures privately with the same version and full redaction.
New branches use the common ancestor with the default branch. The check runs
after submission and complements local pre-push scanning. It does not reject
a push at the server or scan all previous history.
