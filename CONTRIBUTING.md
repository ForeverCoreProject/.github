# Contributing to TrinityForeverCore

Thanks for helping. This guide applies to every repository in the organization unless a repository has its own
`CONTRIBUTING.md`, which then takes precedence.

## Ground rules

- **No Blizzard IP, ever.** This is a hard rule with no exceptions. Never add client files, extracted client data
  (DBC/DB2, maps, vmaps, mmaps), Blizzard art, audio, code or trademarks, or links to anything that bundles them.
  Read [BLIZZARD_IP_POLICY.md](BLIZZARD_IP_POLICY.md). Pull requests that break it are closed and the content purged.
- **Blizzlike only.** A change makes the game match Blizzard's realms, or fixes the server (crash, packet, pathing, script).
  No custom items, quests or rates. Something only some servers want can be a config switch that is off by default, or a module.
- **Say where it comes from.** Sniff, client data, Wowhead, Questie, a video or a screenshot. Reviewers need to be able to check it.
- **One change per pull request.** Keep it focused, explain what it fixes and how you tested it.
- **Licensing.** Contributions are accepted under the repository's license (GPL-2.0 for `ForeverCore`). Code or data from another
  project must be named in the pull request and be compatible with that license.

## How to send a change

1. Open or find an issue for anything non-trivial, so the approach can be agreed first.
2. Fork the repository and create a branch from `main`.
3. Make the change, following the repository's style (`.editorconfig`, and TrinityCore's code style for C++).
4. Open a pull request against `main` and fill in the template. CI must pass.
5. A maintainer reviews it. Address feedback by pushing more commits to the same branch.

## Reporting bugs

Use the repository's issue forms. Include what happens, what should happen, steps to reproduce, the client build, and the ids
of any quest, NPC, item or spell involved.

## Security issues

Don't open a public issue. Follow [SECURITY.md](SECURITY.md).

## Conduct

Everyone taking part follows the [Code of Conduct](CODE_OF_CONDUCT.md).
