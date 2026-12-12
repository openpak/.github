<img src="https://raw.githubusercontent.com/openpak/.github/main/profile/brand/openpak-icon-512.png" width="88" height="88" alt="">

# OpenPak

**An open replacement online network for Nintendo, Xbox and PlayStation consoles, and for the
emulators that run their games.**

Official online servers for many consoles are shutting down or already gone. OpenPak runs the
services that let those consoles and their games go online again: accounts, friends, presence,
matchmaking, cloud saves, news and shops. You keep the real console firmware and your own games.
Only the network side is replaced.

[Start here](https://docs.openpak.org/players/start-here/) ·
[openpak.org](https://openpak.org) ·
[Docs](https://docs.openpak.org) ·
[Brand kit](https://github.com/openpak/.github/tree/main/profile/brand) ·
[Status](https://status.openpak.org) ·
[Titles](https://openpak.org/titles) ·
[Downloads](https://openpak.org/downloads) ·
[Discord](https://discord.gg/nMhjnsB6F6)

**New here? Read [how OpenPak fits together](https://github.com/openpak/.github/blob/main/profile/ARCHITECTURE.md).**

> [!WARNING]
> OpenPak is preparing for public alpha. Things will break, accounts and cloud saves may be reset without
> notice, and there is no uptime promise or staffed support window. Keep your own backups and
> please report what you find.

## Where each platform stands

The planned public alpha focuses on **Nintendo Switch hardware** and **Harbor**. Other console families
are visible development tracks and are not yet part of the public alpha. Live per-feature status
is at [openpak.org/features](https://openpak.org/features).

| Platform | Track | What you need |
| --- | --- | --- |
| **Nintendo Switch** | **Alpha candidate** — accounts, console link, friends, NSO check, avatars; partial presence, invitations, matchmaking and cloud saves | Switch with Atmosphère 1.12.2 (fw 22.5.0 / 23.0.0 / 23.0.1 / 23.5.0) + [OpenPak Switch Patcher](https://github.com/openpak/switch-patcher/releases/latest), or [Harbor](https://github.com/openpak/harbor/releases/latest) |
| Wii U and 3DS | Development track (not in public alpha) | [OpenPak Wii U Patcher](https://github.com/openpak/wiiu-patcher) or [OpenPak 3DS Patcher](https://github.com/openpak/3ds-patcher) |
| Wii and DS | Development track (not in public alpha) | [OpenPak Wii Patcher](https://github.com/openpak/wii-patcher) or [OpenPak DS Patcher](https://github.com/openpak/ds-patcher) |
| Xbox and Xbox 360 | Development track (not in public alpha) | DNS setup / experimental emulators ([Berth](https://github.com/openpak/berth), [Wharf](https://github.com/openpak/wharf)); patchers not released yet |
| PlayStation 3, 4 and 5 | Development track (not in public alpha) | Experimental services and [Pier](https://github.com/openpak/pier) (PS3); no supported alpha setup yet |

Per-game status is at [openpak.org/titles](https://openpak.org/titles), and observed multiplayer
evidence is tracked in [Verified titles](https://docs.openpak.org/contributors/verified-titles/).

## Emulators

OpenPak maintains independent emulator forks designed to boot real console firmware and connect to
OpenPak like a real console. Report OpenPak fork issues to the OpenPak repo, not upstream.

| Emulator | Console | Based on | State |
| --- | --- | --- | --- |
| [Harbor](https://github.com/openpak/harbor) | Switch | Eden | **Alpha candidate** (Linux x86_64 and Android ARM64; replaces retired Switch forks) |
| [Quay](https://github.com/openpak/quay) | Wii U | Cemu | Early development track (replaces retired Cemu fork) |
| [Marina](https://github.com/openpak/marina) | Wii, GameCube | Dolphin | Early development track (replaces retired Dolphin fork) |
| [Azahar](https://github.com/openpak/azahar) | 3DS | Azahar | Transitional development track (no public download) |
| [melonDS](https://github.com/openpak/melonds) | DS | melonDS | Transitional development track (no public download) |
| [Wharf](https://github.com/openpak/wharf) | Xbox 360 | Xenia Edge | Experimental development track |
| [Berth](https://github.com/openpak/berth) | Xbox | xemu | Experimental development track |
| [Pier](https://github.com/openpak/pier) | PlayStation 3 | RPCS3 | Experimental development track |

## Finding your way around

There is one repository per service. Browse by GitHub topic:

- **Platform:**
  [`switch`](https://github.com/orgs/openpak/repositories?q=topic%3Aswitch) ·
  [`wiiu`](https://github.com/orgs/openpak/repositories?q=topic%3Awiiu) ·
  [`3ds`](https://github.com/orgs/openpak/repositories?q=topic%3A3ds) ·
  [`wii`](https://github.com/orgs/openpak/repositories?q=topic%3Awii) ·
  [`ds`](https://github.com/orgs/openpak/repositories?q=topic%3Ads) ·
  [`xbox`](https://github.com/orgs/openpak/repositories?q=topic%3Axbox) ·
  [`xbox360`](https://github.com/orgs/openpak/repositories?q=topic%3Axbox360) ·
  [`ps3`](https://github.com/orgs/openpak/repositories?q=topic%3Aps3) ·
  [`core`](https://github.com/orgs/openpak/repositories?q=topic%3Acore)
- **Kind:**
  [`infra`](https://github.com/orgs/openpak/repositories?q=topic%3Ainfra) ·
  [`game-server`](https://github.com/orgs/openpak/repositories?q=topic%3Agame-server) ·
  [`client`](https://github.com/orgs/openpak/repositories?q=topic%3Aclient) ·
  [`emulator`](https://github.com/orgs/openpak/repositories?q=topic%3Aemulator) ·
  [`tool`](https://github.com/orgs/openpak/repositories?q=topic%3Atool) ·
  [`library`](https://github.com/orgs/openpak/repositories?q=topic%3Alibrary)

Good places to start:

- [`account`](https://github.com/openpak/account): console-agnostic account, friends, presence and moderation core.
- [`website`](https://github.com/openpak/website): `openpak.org`, account portal, title catalogue and public API.
- [`nx-baas`](https://github.com/openpak/nx-baas): Switch account, device-auth and linking adapter.
- [`switch-nex`](https://github.com/openpak/switch-nex) and [`npln`](https://github.com/openpak/npln): Switch NEX and NPLN game-server hosts.
- [`nex`](https://github.com/openpak/nex): Wii U and 3DS NEX/PRUDP game-server host.
- [`switch-patcher`](https://github.com/openpak/switch-patcher) and [`harbor`](https://github.com/openpak/harbor): Switch console setup tool and Switch emulator.
- [`app`](https://github.com/openpak/app): companion app (Android builds published; iOS not yet).
- [`docs`](https://github.com/openpak/docs): source of [docs.openpak.org](https://docs.openpak.org).

## Standing on shoulders

OpenPak builds on the work of [Pretendo Network](https://github.com/PretendoNetwork),
[WiiLink](https://github.com/WiiLink24), [Kinnay](https://github.com/kinnay) (NintendoClients
and the Game Server List), [nex-go](https://github.com/PretendoNetwork/nex-go) and the upstream
emulator projects listed above. Forked code keeps its original licence and credits.

## Rules we keep

- **No game or firmware files.** We never ship games, firmware, keys or console data. Use your own console and your own games.
- **The console, not the game.** On Switch, Wii U and 3DS, OpenPak changes where the console connects and leaves game code alone. Wii and DS games have no other way in, so their patchers redirect each game.
- **Clean room.** Implementations we may not legally copy are used only for protocol facts, never for code.
- **Copyleft.** OpenPak's own code is AGPL-3.0-only. Anyone may run their own network.

## Get involved

- **Start playing or testing:** [Start here](https://docs.openpak.org/players/start-here/)
- **Pick a starter task:** [Contributor backlog](https://docs.openpak.org/contributors/backlog/) · [Repository quickstarts](https://docs.openpak.org/contributors/quickstarts/)
- **Contribute:** read [CONTRIBUTING.md](https://github.com/openpak/.github/blob/main/CONTRIBUTING.md)
- **Get help:** read [SUPPORT.md](https://github.com/openpak/.github/blob/main/SUPPORT.md) or visit [openpak.org/help](https://openpak.org/help)
- **Security issues:** report privately via [SECURITY.md](https://github.com/openpak/.github/blob/main/SECURITY.md)
- **Community:** [Discord](https://discord.gg/nMhjnsB6F6) · **Contact:** [contact@openpak.org](mailto:contact@openpak.org)

<sub>OpenPak is an independent community project. It is not affiliated with, endorsed by or
sponsored by Nintendo, Microsoft or Sony. All trademarks belong to their owners.</sub>
