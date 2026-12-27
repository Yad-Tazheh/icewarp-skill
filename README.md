# IceWarp skill for Claude

Teaches Claude how IceWarp Server (Epos, 14.x) works: daemons, files, ports, databases, `tool.sh` and its properties, APIs, WebAdmin, WebClient, the Windows console, mail flow, anti-spam, migration, upgrade, hardening and troubleshooting.

## Install in Claude Code

```
/plugin marketplace add Yad-Tazheh/icewarp-skill
/plugin install icewarp@icewarp-skill
```

While this repository is private, you need to be invited to it and signed in to GitHub with git (`gh auth login`, then `gh auth setup-git`).

Update later:

```
/plugin marketplace update icewarp-skill
/plugin update icewarp@icewarp-skill
```

## Install by hand

Download the ZIP (Code > Download ZIP) and copy `skills/icewarp` to:

- Linux, macOS: `~/.claude/skills/icewarp`
- Windows: `%USERPROFILE%\.claude\skills\icewarp`

## Use

Ask about IceWarp in plain words, for example "outgoing mail is stuck on my IceWarp server". Claude opens the skill by itself. To call it directly, type `/icewarp:icewarp` (plugin) or `/icewarp` (installed by hand).

## Requirements

- Windows x64: nothing. A small Python for the search script is included (`runtime/win-x64`, copied from CPython, licence in `LICENSE.txt`; the files are not signed).
- Linux, macOS: `python3` 3.7 or newer. Without it the skill still works, with plain `grep`.

## Coverage

Share of the option names in the official pages that can be found in this skill: server administration 97%, WebAdmin 100%, WebClient 99%, everything together 95%. Desktop Client pages have only one table (shortcuts, 100%); its settings and screens were added from the page text and are not measured. The Office editors (16%) are thin. All 1816 settings of 14.3.0.16 are listed with the component they change. Being listed is not the same as tested: most facts come from the documentation.

## Limits

- Studied on 14.3.0.16 on Rocky Linux 9. Other versions can differ.
- High availability, Docker parts and the API login come from the documentation only.
- Notes marked `UNCLEAR` or `CONFLICT` need a check on your own server.
- Test changes on a snapshot first.

Unofficial. Not made or supported by IceWarp. IceWarp names and documentation belong to their owner.
