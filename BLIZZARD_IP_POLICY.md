# Hard rule: no Blizzard IP

TrinityForeverCore never hosts, ships or links to Blizzard Entertainment's intellectual property. This is the same line
[TrinityCore](https://github.com/TrinityCore/TrinityCore) holds, and it has **no exceptions**: not for convenience, not for
a test, not "just for a moment".

It applies to every repository, branch, release, package, issue, pull request, discussion, wiki page and document in this
organization, and to anything our documentation links to.

## Never allowed

1. **Client files or anything extracted from them.** DBC and DB2 tables, maps, vmaps, mmaps, cameras, `gt` tables,
   ADT/WDT/WDL/WMO/M2/BLP files, CASC or MPQ archives, audio, video, fonts, interface art, executables and DLLs.
2. **Modified, cracked or repackaged clients**, and launchers, repacks or installers that bundle any of the above.
3. **Blizzard source code or internal material**: leaked server code, internal tools, leaked builds or databases.
4. **Blizzard art and trademarks in our branding.** No World of Warcraft or Blizzard logos, art or screenshots of their
   art in our names, avatars, banners, websites or release pages. Game names may be used only to describe what the
   software is compatible with.

## Allowed (TrinityCore's line)

- **Our own code.** The server, scripts and tools written by contributors.
- **Tools that read your own client.** Extractors, which each server owner runs on their own legally obtained copy.
  We ship the tool and never its output.
- **Facts observed from the game**: ids, numbers, positions, timings and packet structures, from packet captures or
  public databases. Name the source and respect its license.
- **Names of things**, as far as the server needs them to be compatible.

## How it is enforced

- Every pull request and every push to `main` runs the **No Blizzard IP** check. It rejects client file types,
  extracted-data folders and files whose bytes match client formats, whatever they are named. It is a required check
  that nobody can bypass, admins included.
- Reviewers reject anything that breaks this rule, even if the check passes.
- If something slips through, it is removed at once and purged from history, and any release that carried it is withdrawn.
- Anyone who knowingly breaks the rule loses write access. Doing it again leads to a ban under the
  [Code of Conduct](CODE_OF_CONDUCT.md).

## If you're not sure

Ask before you push: open an issue or a discussion that describes the file without attaching it. Assume the answer is no
until a maintainer says yes.

## Reporting

If you find Blizzard IP anywhere in this organization, report it privately to the
[organization owners](https://github.com/orgs/TrinityForeverCore/people) or through a private security advisory
(see [SECURITY.md](SECURITY.md)), so it can be removed before it spreads.
