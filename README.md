# TrinityForeverCore/.github

Organization-wide files for [TrinityForeverCore](https://github.com/TrinityForeverCore).

- `profile/README.md`: the organization's public profile page.
- `BLIZZARD_IP_POLICY.md`: the hard rule that no Blizzard IP is ever hosted, shipped or linked.
- `CODE_OF_CONDUCT.md`, `CONTRIBUTING.md`, `SECURITY.md`, `SUPPORT.md`, `.github/ISSUE_TEMPLATE/` and
  `.github/pull_request_template.md`: GitHub uses these for every repository in the organization that doesn't have its own copy.
- `scripts/check_no_blizzard_ip.py` and `.github/workflows/no-blizzard-ip.yml`: the shared **No Blizzard IP** check.
  Every repository calls it from its own `.github/workflows/no-blizzard-ip.yml` (template in `workflow-templates/`).

A repository's own file always wins over the one here.
