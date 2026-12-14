# Contributing to OpenPak

Thanks for helping. OpenPak is preparing for public alpha. The most useful contributions right now are
reproducible bug reports, real-hardware test results, bounded code fixes, and documentation or
translation improvements.

This file is the organisation default for every repository under `github.com/openpak`. Individual
repositories inherit these rules and override them only where they have a specific reason.

## Testers vs. developers: where to go

| If you want to… | Start here |
| --- | --- |
| Play or test on a Switch or Harbor | [Start here](https://docs.openpak.org/players/start-here/) and [openpak.org/downloads](https://openpak.org/downloads) |
| Check whether a service is down | [status.openpak.org](https://status.openpak.org) |
| Check whether a game is verified | [openpak.org/titles](https://openpak.org/titles) and [Verified titles](https://docs.openpak.org/contributors/verified-titles/) |
| Report a game or connection issue | Open an issue in the repository that serves it (listed on the title's page at [openpak.org/titles](https://openpak.org/titles)), or use [Help](https://openpak.org/help) once signed in |
| Report a website, account or linking bug | Open an issue in [`website`](https://github.com/openpak/website/issues) or [`account`](https://github.com/openpak/account/issues) |
| Report a Switch Patcher, Harbor or app bug | Open an issue in [`switch-patcher`](https://github.com/openpak/switch-patcher/issues), [`harbor`](https://github.com/openpak/harbor/issues) or [`app`](https://github.com/openpak/app/issues) — report OpenPak fork bugs to the OpenPak fork, not upstream |
| Pick up a bounded starter task | Browse the [Contributor backlog](https://docs.openpak.org/contributors/backlog/) and [Repository quickstarts](https://docs.openpak.org/contributors/quickstarts/) |
| Ask a quick question | [OpenPak Discord](https://discord.gg/dmztkueT5u) |
| Report a security vulnerability | **Never in public.** Follow [SECURITY.md](SECURITY.md) |

## Build inputs and permissions

Pin remote GitHub Actions and reusable workflows to a full commit SHA. Keep the upstream
version in a comment so reviewers can compare updates. Declare workflow token permissions
explicitly. Start with read access to repository contents and grant publishing permissions
only to jobs that need them.

Pin external container base images by digest. For multi-platform builds, use the index
digest and check that it includes each target architecture. Review refreshes regularly,
including builder stages. Run services as an explicit unprivileged user. Before changing
the user of an existing service, check volume ownership, writable paths and port bindings.
Document any exception alongside the build definition.

## Repository ownership

OpenPak is not a monorepo: **each service, client and emulator is its own repository** with its
own README, `CHANGELOG.md`, tests and releases. See the
[Repository directory](https://docs.openpak.org/contributors/repositories/) for prefixes, topics
and retired-project redirects.

Repositories are owned by platform and area teams (`core`, `switch`, `wiiu-3ds`, `wii-ds`, `ps3`,
`xbox`, `xbox360`, `clients`, `emulators`, plus reviewers and maintainers). Changes spanning
multiple services are opened as one pull request per repository.

## Reporting bugs and test results

Include enough detail for someone else to reproduce the problem:

- Console or emulator and its exact version (for emulators, also OS and GPU driver)
- System firmware version (for Switch hardware: Atmosphère and OpenPak Switch Patcher versions)
- Game title, exact update version and region (if applicable)
- Exact error code shown on screen
- Steps before the failure and whether it repeats
- Sanitised logs or screenshots

**Privacy and redaction rule — never attach:**

- Passwords, session cookies, auth tokens, internal keys or email addresses
- Game files, ROMs, firmware, `prod.keys`, `title.keys`, `PRODINFO`, certificates or console dumps
- Raw, unredacted packet captures containing device certificates, tokens or other players' IP addresses

## Contributing code

1. **Discuss larger changes first.** Open an issue before starting work bigger than a small fix
   so the approach is agreed before you invest time.
2. **Fork and branch.** Keep each pull request focused on one change. Fork PR checks run with
   read-only permissions and require no organisation secrets.
3. **Run the repository's tests locally.**
   - Go services (independent module check):
     ```sh
     GOWORK=off go vet ./...
     GOWORK=off go test -race ./...
     ```
     Where the README documents database integration tests, run them against a throwaway local
     PostgreSQL container (`go test -tags integration -race -count=1 ./...`).
   - Node/TypeScript services (such as `nn-nncs`): `npm ci && npm run build` (and `npm test` where defined).
   - Console clients, emulators and Flutter app: follow the exact build/test commands in the
     repository README and [Repository quickstarts](https://docs.openpak.org/contributors/quickstarts/).
   - Docs (`openpak/docs`): `mkdocs build --strict`.
4. **Add a test with every fix.** For console-facing handlers, prefer value-stripped reply-shape
   fixtures verified against a real console or emulator.
5. **Write imperative commit messages** explaining what changed and why (for example:
   `Add ban check to NAS login`).

Shared conventions, architecture, port allocations and playbooks live on
[docs.openpak.org](https://docs.openpak.org) (source: [`openpak/docs`](https://github.com/openpak/docs)).

## Clean-room rule

Some third-party implementations of the same console services are source-available under
non-free or incompatible licences.

- **Do not** copy, port, translate or paraphrase their source code, structure, schemas or comments.
- **Do not** use leaked or confidential vendor material, SDKs or official signing keys.
- **Facts are allowed:** ports, hostnames, endpoint paths, opcodes, wire field names/types and
  error codes observed from consoles or public protocol documentation.
- State where protocol facts in your pull request came from, and record non-obvious facts in the
  repository's `docs/provenance.md`.

Read the full [Clean-room rule](https://docs.openpak.org/contributors/clean-room/) before writing
server code.

## Maintainers and triage expectations

OpenPak is a volunteer project preparing for public alpha with **no staffed support hours or guaranteed
response SLA**:

- Maintainers run a **best-effort weekly triage sweep** across open issues and pull requests.
- Security reports take priority over feature requests and regular bugs (see [SECURITY.md](SECURITY.md)).
- Pull requests require maintainer review and passing clean-checkout checks before merge.
- Release tags (`vX.Y.Z`) and production deployments are handled only by maintainers from
  protected release workflows.

## Licence

OpenPak's own services and tools are licensed under **AGPL-3.0-only**. Forks (emulators and
upstream-derived services/clients) keep their upstream licence — check each repository's
`LICENSE` file. Documentation on `docs.openpak.org` is **CC BY-SA 4.0**.

By opening a pull request, you agree that your contribution is licensed under the licence of the
target repository.

## Code of Conduct

Everyone participating in OpenPak spaces agrees to follow the
[Code of Conduct](CODE_OF_CONDUCT.md).
