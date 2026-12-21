# Security policy

## Reporting a vulnerability

Please **do not** report security problems in public issues, pull requests or chat.

Report them privately through GitHub: open the affected repository, go to **Security → Report a vulnerability**
(for `ForeverCore`: <https://github.com/TrinityForeverCore/ForeverCore/security/advisories/new>). Only maintainers can see the report.

Please include:

- what the problem is and what an attacker could do with it,
- the affected component (worldserver, bnetserver, a tool, a script) and version or commit,
- steps or a proof of concept to reproduce it.

We will acknowledge the report as soon as we can, keep you updated while we work on a fix, and credit you in the advisory
unless you would rather stay anonymous.

## Supported versions

Only the latest commit on `main` gets security fixes.

## Scope

In scope: the code in this organization's repositories. Out of scope: third-party servers running this code (report those to
their operators), and problems in upstream TrinityCore that also affect upstream (please report those to TrinityCore as well).
