# Install and Run

**Choose one tool.** You can use the skill without buying the book or signing in to GitHub. If you need a copy, [download and prepare the ZIP](#install-from-a-zip).

- [Claude](#claude-hosted) · Upload the skill ZIP under **Plugins → Add → Upload plugin**.
- [Cursor](#cursor) · Extract the ZIP and put the `strategy-is-criteria` folder in your project's `.cursor/skills/`.
- [ChatGPT](#chatgpt) · Select **Plugins → Skills → Add → Upload** if your workspace allows it.

For another tool, see [platform setup](#platform-setup).

| What you have | Where to start |
|---|---|
| Grok Bot or Muse (Meta) | [Use a chat attachment](#chat-file). No local installation or repository access needed if you have the file. |
| A ZIP someone sent you | [Install from a ZIP](#install-from-a-zip). You can skip Git and GitHub. |
| No files yet | [Download a ZIP](#install-from-a-zip) or [clone with Git](#shared-checkout) for easier updates. |
| A skill folder already in place | [Set up your agent](#platform-setup) and check that it finds the skill. |

[Update](#update) · [Uninstall](#uninstall) · [Troubleshooting](#troubleshooting)

## Install from a ZIP

**Already have a ZIP?** Check that you trust the sender and inspect the contents before enabling the skill. If you use Claude on the web or desktop and the ZIP already contains `strategy-is-criteria/SKILL.md`, go straight to [Claude hosted](#claude-hosted).

**Downloading from GitHub?** Open the [public repository](https://github.com/strategycriteria-ai/strategy_criteria). Select `main`, then **Code → Download ZIP**.

1. Extract the ZIP. Find the folder containing both `SKILL.md` and `references/`. Rename that folder to `strategy-is-criteria` if needed. GitHub typically calls it `strategy_criteria-main`.
2. For Grok Bot or Muse, stop here and [prepare the attachment](#chat-file). For hosted Claude, compress the renamed folder and follow [the upload instructions](#claude-hosted). For local agents, copy the entire folder into `~/.agents/skills/` or `%USERPROFILE%\.agents\skills\` in Windows File Explorer. Create any missing folders. If the skill is already there, see [Update](#update).
3. For local agents, confirm that `~/.agents/skills/strategy-is-criteria/SKILL.md` exists, then follow [Platform setup](#platform-setup). The same shared folder works for a ZIP install or a Git clone.

## Chat file

**Already have `strategy-is-criteria.txt`?** Go to [Grok Bot](#grok-bot) or [Muse](#muse). Only attach material you have permission to share with that service. Use fictional or anonymized inputs.

**Have the extracted folder instead?** When sharing copies, include [LICENSE](../LICENSE) and [NOTICE](../NOTICE). The text exporter includes both automatically.

- **No terminal:** Attach `SKILL.md`, the nine Markdown files in `references/`, `LICENSE` and `NOTICE` together. If your app rejects Markdown, use plain-text copies. The instructions alone do not contain the frameworks.
- **One file:** If your ZIP has no `scripts/` directory, [download the source ZIP](https://github.com/strategycriteria-ai/strategy_criteria/archive/refs/heads/main.zip) and extract it first. From the folder containing `SKILL.md`, run [the exporter](../scripts/export_chat.py) with Python 3.9 or newer. On macOS or Linux, use `python3 scripts/export_chat.py`. On Windows, use `py scripts/export_chat.py`. It creates `strategy-is-criteria.txt` **beside** the folder, without overwriting an existing file.

**Check the attachment** before using a real example:

> Find F077 in the attached file. What is its title, and which printed pages does it cite? If you cannot find the entry, say so.

The entry is **BEP, pages 172–173**. This checks that the agent can read one framework, not that it has saved the whole file. If the entry is missing, reattach the file or send `references/domain-5-finance-investment.md` separately. Then try a [sample question](../README.md#more-examples).

## Shared checkout

Use Git if you want to pull updates. Cloning this public repository over HTTPS does not require a GitHub account.

macOS/Linux:

```bash
mkdir -p ~/.agents/skills
git clone https://github.com/strategycriteria-ai/strategy_criteria.git ~/.agents/skills/strategy-is-criteria
test -f ~/.agents/skills/strategy-is-criteria/SKILL.md
```

PowerShell:

```powershell
New-Item -ItemType Directory -Force -Path "$HOME/.agents/skills" | Out-Null
git clone https://github.com/strategycriteria-ai/strategy_criteria.git "$HOME/.agents/skills/strategy-is-criteria"
Test-Path "$HOME/.agents/skills/strategy-is-criteria/SKILL.md"
```

The last command checks for `SKILL.md`. It succeeds silently on macOS and Linux and prints `True` in PowerShell.

If you already use SSH with GitHub, you can substitute `git@github.com:strategycriteria-ai/strategy_criteria.git` for the HTTPS URL.

## Platform setup

| Agent | Skill location | How to check | How to use it |
|---|---|---|---|
| [Claude Code](#claude-code) | `~/.claude/skills/strategy-is-criteria` link | New session | `/strategy-is-criteria` |
| [Claude hosted](#claude-hosted) | Upload ZIP | Plugins or Skills | Ask for `strategy-is-criteria` |
| [ChatGPT](#chatgpt) | Workspace skill upload | Skills tab | Ask for `strategy-is-criteria` |
| [Codex](#codex) | Shared folder | `/skills` in the CLI or IDE, Skills in the app | `$strategy-is-criteria` |
| [Cursor](#cursor) | Shared folder or `~/.cursor/skills/strategy-is-criteria` | New Agent session | Ask for `strategy-is-criteria` |
| [Gemini CLI](#gemini-cli) | Shared folder | `/skills list` | Ask for `strategy-is-criteria` |
| [OpenClaw](#openclaw) | Shared folder or managed copy | `openclaw skills check` | `/skill strategy-is-criteria` |
| [OpenCode](#opencode) | Shared folder | Available skills | Ask for `strategy-is-criteria` |
| [Hermes Agent](#hermes-agent) | External directory or native folder | `/skills` | `/strategy-is-criteria` |
| [Grok Bot](#grok-bot) | Chat attachment; optional private skill | [File check](#chat-file) | Ask by name if saved |
| [Muse](#muse) | Chat attachment | [File check](#chat-file) | Ask Muse to use the file |

### Claude Code

Link the shared folder to Claude Code's skills directory.

macOS/Linux:

```bash
mkdir -p ~/.claude/skills
ln -s ~/.agents/skills/strategy-is-criteria ~/.claude/skills/strategy-is-criteria
test -f ~/.claude/skills/strategy-is-criteria/SKILL.md
```

PowerShell:

```powershell
New-Item -ItemType Directory -Force -Path "$HOME/.claude/skills" | Out-Null
New-Item -ItemType Junction -Path "$HOME/.claude/skills/strategy-is-criteria" -Target "$HOME/.agents/skills/strategy-is-criteria"
Test-Path "$HOME/.claude/skills/strategy-is-criteria/SKILL.md"
```

Start a new session and invoke `/strategy-is-criteria`, or make a matching natural-language request. See [Claude Code Skills](https://code.claude.com/docs/en/skills).

### Claude hosted

Your ZIP should have one top-level folder, `strategy-is-criteria/`, with `SKILL.md` directly inside it. Renaming the ZIP file alone leaves the internal folder unchanged.

1. Open **Plugins → Add → Upload plugin**. If your sidebar shows **Customize**, use **Customize → Skills → + → Create skill → Upload a skill**.
2. Select the ZIP and check that the skill is enabled. If uploads are unavailable, check your organization's settings in the [Claude Skills guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

**Packaging from Git** is optional. From the parent of a clean `strategy-is-criteria` clone, run the second command to package only committed files. Run the first command as well if you need a fresh clone.

```bash
git clone https://github.com/strategycriteria-ai/strategy_criteria.git strategy-is-criteria
git -C strategy-is-criteria archive --format=zip --prefix=strategy-is-criteria/ --output=../strategy-is-criteria.zip HEAD SKILL.md references agents adapters LICENSE NOTICE
```

These commands also work in PowerShell. They save `strategy-is-criteria.zip` beside the clone.

### ChatGPT

If your workspace allows uploads, open **Plugins → Skills → Add → Upload from your computer**. Review the skill and confirm it is available after scanning. Ask ChatGPT to use `strategy-is-criteria` by name. See [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) for eligibility and workspace controls.

### Cursor

For just this project, check for `.cursor/skills/strategy-is-criteria/SKILL.md` with `references/` beside it. Open a new Agent session and ask it to use `strategy-is-criteria`.

For all projects, Cursor reads `~/.agents/skills/strategy-is-criteria` directly. If you prefer Cursor's own path, use the optional link below. Choose one location.

macOS/Linux:

```bash
mkdir -p ~/.cursor/skills
ln -s ~/.agents/skills/strategy-is-criteria ~/.cursor/skills/strategy-is-criteria
test -f ~/.cursor/skills/strategy-is-criteria/SKILL.md
```

PowerShell:

```powershell
New-Item -ItemType Directory -Force -Path "$HOME/.cursor/skills" | Out-Null
New-Item -ItemType Junction -Path "$HOME/.cursor/skills/strategy-is-criteria" -Target "$HOME/.agents/skills/strategy-is-criteria"
Test-Path "$HOME/.cursor/skills/strategy-is-criteria/SKILL.md"
```

Start a new Agent session and ask it to use `strategy-is-criteria`. See [Cursor Agent Skills](https://cursor.com/docs/skills).

### Codex

Start a new session. Find the skill in the app's Skills view or use `/skills` in the CLI or IDE. Try this request.

```text
Use $strategy-is-criteria. Four buyers signed letters of intent, but none has
committed to pay. We have six weeks to test a new market and need a partner
to sell there. Should we launch now? Answer with what we know.
```

Compare the reply with the [fictional example](../README.md#quick-start). See [Codex Skills](https://developers.openai.com/codex/skills/) for more setup options.

### Gemini CLI

Start a new session, run `/skills list`, then ask Gemini to use `strategy-is-criteria` for the decision. See [Gemini CLI Agent Skills](https://geminicli.com/docs/cli/using-agent-skills/).

### OpenClaw

OpenClaw can use the shared folder with its default settings. To install a managed copy in the active state directory, run both commands below.

```bash
openclaw skills install ~/.agents/skills/strategy-is-criteria --global
openclaw skills check
```

`--global` installs into the active `$OPENCLAW_STATE_DIR/skills` directory, which defaults to `~/.openclaw/skills`. Start a new session and enter the following command.

```text
/skill strategy-is-criteria
```

See [OpenClaw Skills](https://docs.openclaw.ai/tools/skills).

### OpenCode

Start a new session and ask the agent to use `strategy-is-criteria` from the shared folder. See [OpenCode Skills](https://opencode.ai/docs/skills).

### Hermes Agent

Merge the supplied [`adapters/hermes-config.yaml`](../adapters/hermes-config.yaml) entry into your existing configuration.

- macOS/Linux: `~/.hermes/config.yaml`
- PowerShell: `$HOME/.hermes/config.yaml`

```yaml
skills:
  external_dirs:
    - ~/.agents/skills
```

Preserve other `skills.external_dirs` entries. Start a new session, run `/skills`, and invoke `/strategy-is-criteria`.

If Hermes cannot read the shared folder, copy the extracted `strategy-is-criteria` folder into `~/.hermes/skills/` or use Git as shown below.

macOS/Linux:

```bash
mkdir -p ~/.hermes/skills
git clone https://github.com/strategycriteria-ai/strategy_criteria.git ~/.hermes/skills/strategy-is-criteria
```

PowerShell:

```powershell
New-Item -ItemType Directory -Force -Path "$HOME/.hermes/skills" | Out-Null
git clone https://github.com/strategycriteria-ai/strategy_criteria.git "$HOME/.hermes/skills/strategy-is-criteria"
```

See [Hermes Agent Skills](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills).

### Grok Bot

1. In a direct chat with your Bot, [attach the file](https://docs.grok.com/grok-bot/files-and-results). Run the [file check](#chat-file), then ask a question: “Use the attached Strategy Is Criteria guide. Would 90 cups a day cover the costs in this café example?” Include the [figures](../README.md#more-examples).
2. If the process works, you can ask: “Save this analysis workflow as a private skill called `strategy-is-criteria`. When the reference file is missing, ask me for it.” Skip this step for one-time use.
3. Ask the Bot to use `strategy-is-criteria` by name. A saved workflow may still need the attachment. If the Bot can’t find the skill, look under **Connect apps → connected count → Private skills**. Private skills can be available to your other Bots. See [Grok Bot skills and routines](https://docs.grok.com/grok-bot/skills-routines-and-automations).

### Muse

In **Meta’s Muse app or web chat**, [upload the file](https://www.meta.com/help/superintelligence/2074655449783957/), run the [file check](#chat-file), then ask: “Use the attached Strategy Is Criteria guide to answer this question: …” Continue in the same conversation. If Muse can no longer read the file, attach it again.

This uses a document as context. It does not register a new [built-in Muse skill](https://www.meta.com/help/superintelligence/2797651547267109/) or require Muse Code.

## Update

**Grok Bot and Muse.** Attach the new file, specify which version to use and repeat the [file check](#chat-file). For a saved Grok Bot workflow, ask the Bot to update it as well. A local Git update does not replace chat attachments.

**ZIP install.** Back up any edits outside the skills directory. Extract the new version separately and replace the old folder at the same path. Hosted Claude users should [upload the updated ZIP](#claude-hosted). ZIP installs do not receive Git updates.

**Git install.** Pull changes from the shared checkout. If you cloned directly into an agent's folder, substitute that path.

macOS/Linux:

```bash
git -C ~/.agents/skills/strategy-is-criteria pull --ff-only
```

PowerShell:

```powershell
git -C "$HOME/.agents/skills/strategy-is-criteria" pull --ff-only
```

Start a new session after updating. Links and external directories still point to the same folder.

**OpenClaw managed copy.** After updating the shared folder, run the following command only if you want to overwrite the managed copy.

```bash
openclaw skills install ~/.agents/skills/strategy-is-criteria --global --force
```

## Uninstall

**Grok Bot and Muse.** There is no local skill to uninstall for the attachment method. Manage uploaded files and any saved private skill in the service where you used them.

These commands permanently remove the selected installation. Run only the lines that match your setup. Before deleting the shared folder, check whether other agents still need it. Remove any links you created for Cursor or Claude Code first.

OpenClaw managed copy, macOS/Linux:

```bash
rm -rf "${OPENCLAW_STATE_DIR:-$HOME/.openclaw}/skills/strategy-is-criteria"
```

OpenClaw managed copy, PowerShell:

```powershell
$OpenClawState = if ($env:OPENCLAW_STATE_DIR) { $env:OPENCLAW_STATE_DIR } else { "$HOME/.openclaw" }
Remove-Item -Recurse -Force "$OpenClawState/skills/strategy-is-criteria"
```

Shared checkout and Claude link, macOS/Linux:

```bash
rm ~/.claude/skills/strategy-is-criteria
rm -rf ~/.agents/skills/strategy-is-criteria
```

Shared checkout and Claude junction, PowerShell:

```powershell
Remove-Item "$HOME/.claude/skills/strategy-is-criteria"
Remove-Item -Recurse -Force "$HOME/.agents/skills/strategy-is-criteria"
```

If Hermes still uses other skills in `~/.agents/skills`, keep that entry in `skills.external_dirs`. Otherwise, you can remove the entry. Remove hosted copies through Claude's Plugins or Skills interface.

## Troubleshooting

If the skill is missing, first check the folder depth. A common ZIP mistake is `strategy-is-criteria/strategy-is-criteria/SKILL.md`. Move the inner folder up one level so the skill name appears only once.

1. Confirm the folder is named `strategy-is-criteria` and contains `SKILL.md` and `references/`. The header of `SKILL.md` should include `name: strategy-is-criteria` and a description beginning `Use when `.
2. Start a new session and use the check in the [platform table](#platform-setup). Restart the agent if it still shows an older version.
3. Check that your agent is allowed to load skills in this workspace. For Claude Code or Hermes, check the link or directory setting above.

Return to the [README](../README.md), read the [two-turn walkthrough](use-case-market-entry.md), or see the [maintenance contract](maintaining.md).
