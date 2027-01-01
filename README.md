# Hive

Share one working agreement between Codex and Claude Code. Hive also
includes a review skill, a sample project policy and an optional Git hook.
It works locally without a service account.

## Try it in a temporary home

Use Python 3.10+ and Git on macOS or Linux. Run from a stable checkout.

```sh
git clone https://github.com/heiyukidev/hive.git
cd hive
demo=$(mktemp -d)
HOME="$demo" python3 scripts/install.py install
cat "$demo/.codex/AGENTS.md"
HOME="$demo" python3 scripts/install.py remove
```

## Install for your user

Read [the agreement](AGENTS.md) and [the review skill](shared/skills/hive-review/SKILL.md)
first. Preview the paths, then install.

```sh
python3 scripts/install.py plan
python3 scripts/install.py install
```

The installer links AGENTS.md to `~/.codex/AGENTS.md` and `~/.claude/CLAUDE.md`.
It links hive-review under both `~/.agents/skills` and `~/.claude/skills`.
It checks for conflicting targets before creating links. If you already have
instructions, keep them and copy the sections you want manually. Review
updates before pulling as links follow the checkout. Restart your clients.
Run `python3 scripts/install.py remove` before moving the checkout. This
removes only links pointing to these sources and leaves parent directories.

## Adapt it to a project

Use [the example](examples/project.md) for repo-specific commands and
[the coding standards](CODING_STANDARDS.md) as a starting point. Keep local
overrides separate. Ask for a hive-review of a branch with the base revision
and acceptance criteria. The reviewer reports the revisions, evidence and
any blockers.

To check staged whitespace in this clone, run `.githooks/pre-commit` or
enable it with `git config --local core.hooksPath .githooks` if you have no
existing hooks or hooks path. Undo that setting with
`git config --local --unset core.hooksPath`. Installation leaves Git settings alone.

[MIT license](LICENSE)
