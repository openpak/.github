# Security policy

OpenPak handles player accounts, linked consoles, sessions and online game traffic, so security
reports come first.

## Reporting a vulnerability privately

**Never report a security vulnerability in a public GitHub issue, pull request, discussion or
Discord channel.**

Use one of these monitored private channels:

1. **Preferred — GitHub Private Vulnerability Reporting:** open the affected repository on
   `github.com/openpak`, go to the **Security** tab, and select **Report a vulnerability**.
2. **Email:** send a report to [contact@openpak.org](mailto:contact@openpak.org) with
   `[Security]` in the subject line.

## What to include (and what to leave out)

Please include:

- The affected service, hostname or repository (and commit/version if known)
- Impact: what an attacker can access, modify or disrupt
- Minimal steps to reproduce or a proof of concept tested **only against your own account**

Please **do not** include or send:

- Other players' personal data, accounts or credentials
- Raw console dumps, `prod.keys`, `PRODINFO`, firmware or copyrighted game files
- Production secrets or full unredacted captures when a minimal redacted excerpt demonstrates the bug

## Safe-harbour guidelines

When researching a vulnerability:

- Test only against your own accounts, consoles or a local self-hosted stack.
- Do not access, modify or keep other people's data.
- Do not run denial-of-service, flooding or destructive tests against `openpak.org` or its relays.

## Triage and disclosure timeline

OpenPak is a volunteer project in public alpha. Security reports still receive top priority:

- **Acknowledgement:** best-effort target within **7 days**.
- **Updates:** we will keep you informed as we reproduce, fix and verify the issue.
- **Disclosure:** please coordinate public disclosure until a fix is deployed to `openpak.org`
  and released. We will credit you in release notes unless you prefer to stay anonymous.

## Scope

**In scope:**

- Active repositories under `github.com/openpak`
- Live services on `openpak.org` and its subdomains (`*.openpak.org`)
- Official OpenPak client releases (`switch-patcher`, `harbor`, `app` and active console patchers)

**Out of scope:**

- Archived or retired repositories (see the
  [retired-project directory](https://docs.openpak.org/contributors/repositories/#retired-and-superseded-projects))
- Console vendors' own firmware and retail games
- Upstream projects we fork (report upstream vulnerabilities to the upstream project; also let us
  know privately if an OpenPak fork is affected)
- Denial-of-service / volumetric load testing, spam and social engineering

## Supported versions

Only the latest release of each active service and client, and what currently runs on
`openpak.org`, are supported. OpenPak is in public alpha; there are no long-term support branches.
