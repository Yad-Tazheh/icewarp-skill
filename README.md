<div align="center">

<img src=".github/logo.png" alt="IceWarp logo" width="420">

# IceWarp Skill for Claude

### Ask Claude about your IceWarp server in plain words.

**Unofficial community project, not made or supported by IceWarp.**

![Version](https://img.shields.io/badge/version-1.14.0-blue)
![IceWarp](https://img.shields.io/badge/IceWarp-14.x-orange)
![Claude Code](https://img.shields.io/badge/Claude%20Code-plugin-purple)
![Coverage](https://img.shields.io/badge/coverage-98%25-brightgreen)
![Unofficial](https://img.shields.io/badge/unofficial-community%20project-lightgrey)

[Install](#-quick-install) · [Features](#-what-it-can-do) · [Examples](#-ask-it-things-like) · [How it works](#-how-it-works) · [Inside](#-what-is-inside) · [Safety](#-safety-built-in) · [Coverage](#-coverage) · [Limits](#-limits)

</div>

---

## 🚀 Quick install

Run these two commands in Claude Code:

```
/plugin marketplace add Yad-Tazheh/icewarp-skill
/plugin install icewarp@icewarp-skill
```

**Update later:** one command, then load the new version.

```
/icewarp:update
/reload-plugins
```

On version 1.11.0 or older this command is not there yet. Get it once with:

```
/plugin marketplace update icewarp-skill
/plugin update icewarp@icewarp-skill
```

Prefer automatic updates? Type `/plugin`, open **Marketplaces**, choose `icewarp-skill` and turn auto-update on.

Want to install by hand? See [More details](#-more-details).

---

## ✨ What it can do

| | Area | What Claude learns |
|:-:|---|---|
| 🧩 | Daemons and ports | Which services run and which ports they use |
| 🔧 | `tool.sh` and settings | Its properties and how to read or change them |
| 🌐 | WebAdmin | The admin web console |
| 💻 | WebClient | The webmail client |
| 🪟 | Windows Remote Console | Where each menu, tab and option is in the Windows console |
| 🔌 | APIs | Commands, request format and examples |
| 📨 | Mail flow | How mail moves through the server |
| 🚫 | Anti-spam and antivirus | Filters, scanning and attachment blocking |
| 👥 | GroupWare and TeamChat | Calendars, contacts and chat |
| 📱 | Clients | Outlook Sync, Desktop Client, mobile and Office editors |
| 🚚 | Migration | Moving to or from IceWarp |
| 📈 | Upgrade | Steps before and after an upgrade |
| 🔒 | Hardening | Making the server safer |
| 🩺 | Troubleshooting | Finding and fixing common problems |

---

## 💬 Ask it things like

- 📤 "Outgoing mail is stuck. Where do I look first?"
- 🔌 "Which ports does my IceWarp server use?"
- 🌐 "How do I change a setting in WebAdmin?"
- 💻 "Users cannot log in to WebClient. What should I check?"
- 🚫 "How do I set up attachment blocking?"
- 📈 "What should I check before I upgrade?"
- 🚚 "How do I move mailboxes from another server?"
- 🔒 "Which settings make this server harder to attack?"

---

## 🧭 How it works

Claude searches the reference files for the lines that match your question and answers from them, instead of relying on memory.

```mermaid
flowchart LR
    Q["❓ Your question"] --> S["📄 SKILL.md"]
    S --> F["🔎 scripts/find.py"]
    F --> R["📚 Only matching lines of references/"]
    R --> A["💡 Answer"]
```

---

## 📦 What is inside

- 📚 **43 reference files** (about 1 MB) with IceWarp facts and procedures.
- ⚙️ **1816 settings** of IceWarp 14.3.0.16, each with the component it changes.
- 🗺️ **Three visual maps** in `assets/`:
  - `icewarp-internals.html`: how the components connect.
  - `icewarp-components-flowchart.html`: flowcharts of all components, the path of a mail, and one per service. English: `icewarp-components-flowchart.en.html`.
  - `icewarp-config-map.html`: which setting or file changes which component.
- 🛠️ **Scripts** in `scripts/`:
  - `find.py`: search the references. It knows common everyday words and shows the warnings about a setting next to it.
  - `av-test.py`: test the attachment policy with a test mailbox. It sends real test mails.
  - `iw-archive-check.py`: an antivirus filter that refuses archives that cannot be scanned.
  - `console-tree.ps1`: read what is on the Windows Remote Console screen (read only).
- 🐍 **A small Python** for Windows x64, bundled so the search script runs without installing anything.

- 🔄 **`/icewarp:update`** (`skills/update/`): updates the plugin. Runs only when you type it.

File tree (inside `skills/icewarp/`):

```
skills/icewarp/
├── SKILL.md
├── references/        43 reference files
├── assets/            icewarp-internals.html, icewarp-config-map.html, icewarp-components-flowchart.html (+ .en.html)
├── scripts/           find.py, av-test.py, iw-archive-check.py, console-tree.ps1
└── runtime/
    └── win-x64/       bundled Python
```

---

## 🔒 Safety built in

The skill tells Claude to work this way. It cannot force it, so read a command before you approve it.

- 👤 Runs `tool.sh` as the IceWarp owner, never as root.
- 👀 Reads before it writes.
- 🙈 Masks passwords and keys.
- 🏭 Treats a live server as production.
- 📸 Recommends a snapshot first.

---

## 📊 Coverage

Coverage means the share of option names in the official IceWarp pages that can be found in this skill. **It does not mean the facts were tested.**

| Area | Coverage |
|---|:-:|
| 🖥️ Server administration | 100% |
| 🌐 WebAdmin | 100% |
| 💻 WebClient | 100% |
| 📱 Outlook Sync | 93% |
| 📝 Office editors (mostly shortcuts and table names) | 91% |
| 🆘 Support articles | 93% |
| 🏁 Everything together | 98% |

- Desktop Client pages have only one table (shortcuts, 100%). Its other settings and screens were added from the page text and are not measured.
- All 1816 settings of 14.3.0.16 are listed with the component they change.
- Table headings and misprints of the official pages are left out of the count.
- Being listed is not the same as tested: most facts come from the documentation.

---

## 🧰 More details

<details>
<summary>📥 <b>Install by hand</b></summary>

<br>

1. Download the ZIP (Code > Download ZIP).
2. Copy `skills/icewarp` to:
   - Linux, macOS: `~/.claude/skills/icewarp`
   - Windows: `%USERPROFILE%\.claude\skills\icewarp`

</details>

<details>
<summary>📋 <b>Requirements</b></summary>

<br>

- 🪟 **Windows x64:** nothing to install. A small Python for the search script is included (`runtime/win-x64`, copied from CPython, licence in `LICENSE.txt`; the files are not signed).
- 🐧 **Linux, macOS:** `python3` 3.7 or newer. Without it the skill still works, with plain `grep`.

</details>

<details>
<summary>▶️ <b>How to call it</b></summary>

<br>

- As a plugin: `/icewarp:icewarp`
- Installed by hand: `/icewarp`

You can also just ask about IceWarp in plain words, for example "outgoing mail is stuck on my IceWarp server". Claude opens the skill by itself.

</details>

---

## 🚧 Limits

- Studied on 14.3.0.16 on Rocky Linux 9. Other versions can differ.
- High availability, Docker parts and the API login come from the documentation only.
- Notes marked `UNCLEAR` or `CONFLICT` need a check on your own server.
- Test changes on a snapshot first.

---

<div align="center">

**Unofficial community project.** Not made or supported by IceWarp.
IceWarp names, logo and documentation belong to IceWarp.

Found a mistake? Please open an issue on this repository.

</div>
