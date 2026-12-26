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

## Limits

- Studied on 14.3.0.16 on Rocky Linux 9. Other versions can differ.
- High availability, Docker parts and the API login come from the documentation only.
- Notes marked `UNCLEAR` or `CONFLICT` need a check on your own server.
- Test changes on a snapshot first.

Unofficial. Not made or supported by IceWarp. IceWarp names and documentation belong to their owner.
