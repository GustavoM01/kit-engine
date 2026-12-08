# 0016: Secret-blocking hook in every kit

**Status:** Accepted (2026-12-08).

## Context
Kits deny reading secret files in `.claude/settings.json`, but nothing stopped an agent from writing a key or token into a file or a command. LearnApp, moving onto a kit, already had a Claude Code hook for this plus denies for `ssh`, `scp`, `rsync` and `secrets/`. Replacing its settings with the kit's would have weakened it, which hard rule 2 forbids. The engine left the hook out until a project needed it; one now does.

## Decision
Every kit ships `.claude/hooks/block-secrets.sh` (template-owned), wired as a `PreToolUse` hook for `Write`, `Edit`, `MultiEdit`, `NotebookEdit` and `Bash`. It exits 2, which blocks the call, when the input matches a common key or token format (cloud, GitHub, GitLab, Slack, Anthropic, OpenAI, Google, Stripe, private keys). The settings also deny `ssh`, `scp`, `rsync` and reading `secrets/`. The hook is called through `bash`, so it does not depend on the file's executable bit.

## Alternatives
- **Leave it to the CI secret scan:** catches a secret only after it is committed and pushed.
- **A Python hook:** portable without `bash`, but needs Python in every project; Git Bash comes with Git on Windows.
- **Per-project hooks:** a second way of working, and kits without them stay weaker.

## Consequences
A second line of defence before the secret scan, for Claude Code only (other agents ignore `.claude/`). Pattern matching misses unknown formats and may block a harmless string that looks like a key; the agent then uses a placeholder. Existing kits get the hook with `copier update`.
