---
name: update
description: Update the IceWarp plugin to the newest published version. Runs only when the user types /icewarp:update.
disable-model-invocation: true
allowed-tools: Bash(claude plugin marketplace update icewarp-skill) Bash(claude plugin update icewarp@icewarp-skill) PowerShell(claude plugin marketplace update icewarp-skill) PowerShell(claude plugin update icewarp@icewarp-skill)
---

# Update the IceWarp plugin

Run these two commands, one after the other, each as its own call and exactly as written. Use the shell this session has.

1. `claude plugin marketplace update icewarp-skill`
2. `claude plugin update icewarp@icewarp-skill`

Then answer in the user's language, in at most three lines:

- Updated: the old and the new version, and that the user now types `/reload-plugins` (or restarts Claude Code) to load it. You cannot do that step for them.
- Already the newest version: say so; nothing else to do.
- A command failed: show its error line. If the plugin is not installed at user scope, run `claude plugin list` to see its scope and give the user the second command with `--scope project` or `--scope local`. If `claude` is not found, or the skill was copied by hand, say that this command only updates the plugin and point to https://github.com/Yad-Tazheh/icewarp-skill.

Change nothing else: no other plugin, no settings, no files.
