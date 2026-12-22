# ForeverCoreProject

**An open-source, community-run server core for the WoW Forever client (Classic 1.60.1), built on [TrinityCore](https://github.com/TrinityCore/TrinityCore).**

## Why this organization exists

This project started from [ForeverCore](https://github.com/Karrz1/ForeverCore) 0.1.44, which grew out of advocaite's
TrinityCore `forever` branch. We set up an organization, rather than a personal fork, so the project has a home that doesn't
depend on any one person: shared ownership, open review and a place for everyone who plays on it, hosts it or wants to fix it.

## What it's for

- **A Blizzlike server.** The game should play the way Blizzard's realms do. Fixes come from real game data (sniffs, client
  data, live observations) or fix the server itself. Anything else is a switch that is off by default.
- **Open to everyone.** Every repository is public and open source. The server is GPL-2.0, like TrinityCore; each repository
  states its own license. Anyone can build it, run it, change it and share it.
- **No Blizzard IP, ever.** Like TrinityCore, we never ship client files, extracted client data, Blizzard art or code.
  It's a [hard rule](https://github.com/ForeverCoreProject/.github/blob/main/BLIZZARD_IP_POLICY.md) with no exceptions.
- **Built in the open.** Questions, ideas, bugs, decisions and changes happen in public discussions, issues and pull requests.

## Repositories

| Repository | What it is |
|---|---|
| **Server** | |
| [ForeverCore](https://github.com/ForeverCoreProject/ForeverCore) | The server: worldserver, database and tools |
| [ForeverBnetServer](https://github.com/ForeverCoreProject/ForeverBnetServer) | The login server (bnetserver): REST login, Battle.net services and the realm list |
| [ForeverBots](https://github.com/ForeverCoreProject/ForeverBots) | Party, dungeon, raid, battleground and world bots, built on agatho's PlayerbotV2 |
| [BotBridge](https://github.com/ForeverCoreProject/BotBridge) | Lets a language model (Ollama or any OpenAI-style API) talk and act for the bots |
| **Hosting** | |
| [ForeverDeploy](https://github.com/ForeverCoreProject/ForeverDeploy) | Where the Forever realms are defined and launched: realms, website, launcher, addons and infrastructure |
| [ForeverLauncher](https://github.com/ForeverCoreProject/ForeverLauncher) | Launcher and account website for a ForeverCore server |
| **Addons** | |
| [ForeverBotsAddon](https://github.com/ForeverCoreProject/ForeverBotsAddon) | One-click bot companions |
| [ForeverBotsPanel](https://github.com/ForeverCoreProject/ForeverBotsPanel) | A movable bot orders panel in 12 languages |
| [Sellswords](https://github.com/ForeverCoreProject/Sellswords) | Where to hire bots: broker map pins and a waypoint to the nearest |
| [ForeverGMPanel](https://github.com/ForeverCoreProject/ForeverGMPanel) | A Game Master window |
| [ForeverDots](https://github.com/ForeverCoreProject/ForeverDots) | Countdown bars for your damage-over-time spells |
| [ForeverCombatNameplates](https://github.com/ForeverCoreProject/ForeverCombatNameplates) | Native nameplates for your combat opponents |
| [ForeverBinds](https://github.com/ForeverCoreProject/ForeverBinds) | Reapplies your saved keybindings after login |
| [Passport](https://github.com/ForeverCoreProject/Passport) | Saves your character as a code you can bring to another server |
| **Organization** | |
| [.github](https://github.com/ForeverCoreProject/.github) | This profile, the shared policies, the default contributing, conduct and security files, and the No Blizzard IP check |

## Get involved

- **Have a question or an idea?** Every repository has a **Discussions** tab. For the server, start at
  [ForeverCore discussions](https://github.com/ForeverCoreProject/ForeverCore/discussions).
- **Found a bug?** Open an issue in the relevant repository (for the server,
  [here](https://github.com/ForeverCoreProject/ForeverCore/issues/new/choose)) with what happens, what should happen and the
  quest, NPC, item or spell ids.
- **Have a fix?** Read [CONTRIBUTING.md](https://github.com/ForeverCoreProject/.github/blob/main/CONTRIBUTING.md) and send a pull request.
- **Found a security problem?** Report it privately. See [SECURITY.md](https://github.com/ForeverCoreProject/.github/blob/main/SECURITY.md).

Everyone taking part follows our [Code of Conduct](https://github.com/ForeverCoreProject/.github/blob/main/CODE_OF_CONDUCT.md).

## Credits

Thanks to the [TrinityCore](https://github.com/TrinityCore/TrinityCore) project and its contributors, to advocaite, who started
the `forever` branch, and to Karrz1 and ForeverCore's contributors. Their history lives in those repositories.

<sub>World of Warcraft and its data, names and client files belong to Blizzard Entertainment. This project is not affiliated
with or endorsed by Blizzard Entertainment, and it ships no Blizzard client files.</sub>
