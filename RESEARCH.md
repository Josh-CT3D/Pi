# 🔬 RESEARCH.md — The Intelligence
**Project Pi | CT3D, LLC**
_Deep-dive reference: API schemas, framework internals, environment requirements, and behavioral quirks._

---

## OpenClaw Framework Internals

### Config File Hierarchy

OpenClaw evaluates configuration in this priority order (highest → lowest):

```
1. Inner config  (/home/node/.openclaw/.openclaw/openclaw.json)  ← authoritative for model, auth, agent behavior
2. Outer config  (/home/node/.openclaw/openclaw.json)            ← channel config, context file paths, name
3. OpenClaw internal defaults
```

The outer config is what you edit. The configure wizard reads it, merges it, and writes/updates the inner config. **The inner config wins on conflicts.**

### Outer Config Schema (openclaw.json)

```json
{
  "name": "Pi",
  "model": "google/gemini-3.1-pro-preview",
  "channels": {
    "discord": {
      "enabled": true,
      "serverId": "1480656090721943663",
      "channelId": "1481096320457375784",
      "intents": ["GUILDS", "GUILD_MESSAGES", "MESSAGE_CONTENT", "DIRECT_MESSAGES"]
    }
  },
  "memory": {
    "enabled": true,
    "path": "/home/node/.openclaw/memory"
  },
  "context": {
    "soulFile": "/home/node/.openclaw/SOUL.md",
    "memoryFile": "/home/node/.openclaw/MEMORY.md",
    "discoveryFile": "/home/node/.openclaw/discovery.md",
    "planFile": "/home/node/.openclaw/plan.md",
    "progressFile": "/home/node/.openclaw/progress.md"
  }
}
```

> **Note:** All paths must use container-side paths (`/home/node/.openclaw/`), NOT host-side paths (`/home/mhinman1455/.openclaw/`).

> **Note:** `serverId` and `channelId` belong in the outer config ONLY. Adding them to the inner config causes a validation error.

### Inner Config Discord Section (what OpenClaw generates)

```json
"channels": {
  "discord": {
    "enabled": true,
    "groupPolicy": "allowlist",
    "streaming": "off",
    "guilds": {
      "1480656090721943663": {
        "requireMention": true,
        "channels": {
          "1481096320457375784": { "allow": true }
        }
      }
    }
  }
}
```

**Critical:** The `guilds` block is required in the inner config for server channel inbound messages to be processed. Without it, `groupPolicy: allowlist` silently drops all server channel messages even if the user is in the user allowlist. This was the root cause of BUG-001.

- `guilds.<serverId>.requireMention: true` — Pi only responds when @mentioned
- `guilds.<serverId>.channels.<channelId>.allow: true` — explicitly allows that channel
- Outer config `serverId`/`channelId` handles outbound routing; inner config `guilds` block handles inbound filtering

**Correct Server ID (from Discord directly):** `1480656090721943663`
**Correct Channel ID:** `1481096320457375784`
> Note: The server ID `1480654327021305907` previously in config was wrong — copy directly from Discord Developer Mode.

No `serverId` or `channelId` at the top level of the discord section — those remain in the outer config only.

### Inner Config — Agent Model Section

```json
"agents": {
  "defaults": {
    "model": {
      "primary": "google/gemini-3.1-pro-preview",
      "fallbacks": ["xai/grok-4", "anthropic/claude-sonnet-4-6", "openai/gpt-5.1-codex"]
    }
  }
}
```

Set the primary model via CLI (survives restarts):
```bash
docker exec pi openclaw config set agents.defaults.model.primary google/gemini-3.1-pro-preview
```

### OpenClaw CLI Reference

| Command | Purpose |
|---------|---------|
| `docker exec -it pi openclaw configure` | Interactive wizard — registers API keys, sets model, configures channels |
| `docker exec pi openclaw config set <key> <value>` | Set a specific config value directly |
| `docker exec pi openclaw pairing list` | Show pending (not-yet-approved) pairing requests |
| `docker exec pi openclaw pairing approve discord <CODE>` | Approve a pairing request from Discord |
| `docker exec pi openclaw doctor --fix` | Remove unrecognized keys from inner config |

### OpenClaw Directory Structure (inside volume)

```
/home/mhinman1455/.openclaw/          ← mounted to /home/node/.openclaw in container
├── openclaw.json                     ← outer config (you edit this)
├── SOUL.md                           ← Pi's identity and personality
├── MEMORY.md                         ← Pi's long-term context
├── discovery.md                      ← Pi's task intake log
├── plan.md                           ← Pi's active plan
├── progress.md                       ← Pi's progress tracker
├── memory/                           ← Pi's persistent memory store
└── .openclaw/                        ← OpenClaw internal data (auto-generated)
    ├── openclaw.json                 ← inner config (authoritative)
    ├── openclaw.json.bak             ← configure wizard backups
    ├── agents/
    │   └── main/
    │       └── sessions/             ← session state (safe to delete if paths change)
    ├── credentials/
    │   ├── discord-pairing.json      ← Discord pairing data
    │   └── discord-default-allowFrom.json  ← Discord allowlist
    ├── devices/
    │   ├── paired.json               ← approved operator devices
    │   └── pending.json              ← pending device requests
    └── memory/
        └── main.sqlite               ← Pi's memory database
```

---

## Discord Bot Configuration

### Required Privileged Gateway Intents
All three must be enabled in Discord Developer Portal → App → Bot → Privileged Gateway Intents:
- **Presence Intent** ✓
- **Server Members Intent** ✓
- **Message Content Intent** ✓ (critical — without this, Pi cannot read message content in server channels)

### Required Bot Permissions (Channel Level)
- **View Channel** ✓
- **Send Messages** ✓
- **Read Message History** ✓

### Discord Allowlist File Schema
`/home/mhinman1455/.openclaw/.openclaw/credentials/discord-default-allowFrom.json`
```json
{
  "version": 1,
  "allowFrom": [
    "659016536358649856"
  ]
}
```
Discord user IDs are 18-digit integers. Get them via Discord → Settings → Advanced → Developer Mode → right-click user → Copy User ID.

### Pairing Flow
1. User sends any message to Pi (DM or server channel)
2. Pi DMs the user a pairing code
3. Owner approves: `docker exec pi openclaw pairing approve discord <CODE>`
4. User can now interact with Pi

> **Note:** Pairing may need to be re-done after running `openclaw configure`. DM pairing appears more persistent than server channel pairing.

### Env Variables Required
```
DISCORD_BOT_TOKEN=<bot token from Developer Portal → App → Bot → Reset Token>
DISCORD_SERVER_ID=<right-click server in Discord → Copy Server ID>
DISCORD_CHANNEL_ID=<right-click channel in Discord → Copy Channel ID>
```

---

## Google Gemini API

### Correct Environment Variable Name
```
GOOGLE_API_KEY=<your key>    ← CORRECT
GEMINI_API_KEY=<your key>    ← IGNORED by OpenClaw
```

### Key Registration Requirement
Setting `GOOGLE_API_KEY` in `.env` is insufficient alone. The key must also be registered in OpenClaw's internal auth store:
```bash
docker exec -it pi openclaw configure
# → Navigate to Model section → enter API key when prompted
```

### Model String Format
```
google/gemini-3.1-pro-preview
google/gemini-2.5-pro
google/gemini-2.0-flash
```
Prefix must be `google/`. Model `google/gemini-3.1-pro-preview` is the current primary.

### Where to Get a Key
1. Go to Google AI Studio (aistudio.google.com)
2. Sign in → Get API key → Create API key
3. Copy immediately — cannot be viewed again after creation

---

## Multi-Provider Setup

### Supported Providers (as of 2026-03-18)
| Provider | Model String | Alias |
|----------|-------------|-------|
| Google | `google/gemini-3.1-pro-preview` | — |
| xAI | `xai/grok-4` | Grok |
| Anthropic | `anthropic/claude-sonnet-4-6` | — |
| OpenAI | `openai/gpt-5.1-codex` | GPT |

### Configure Wizard Side Effects
Running `openclaw configure` to add providers:
- Backs up inner config (`openclaw.json.bak`, `.bak.1`, etc.)
- Regenerates portions of the inner config
- **May reset Discord server channel pairing** — DMs appear unaffected
- Does NOT modify outer `openclaw.json`

### Fallback Chain (current)
```
Primary: google/gemini-3.1-pro-preview
    ↓ (on failure)
xai/grok-4
    ↓
anthropic/claude-sonnet-4-6
    ↓
openai/gpt-5.1-codex
```
