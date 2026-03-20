# Pi — OpenClaw Configuration

## Where to Save This File

Save as: `/home/admin/.openclaw/openclaw.json`

> This is Pi's core configuration file. It tells OpenClaw who Pi is, which AI model to use, which communication channels to enable, and where to find Pi's memory and identity files.
>
> **Important:** The `docker-compose.yml` environment variables take higher priority than this file. This file acts as a structured fallback and feature declaration — particularly for enabling the Discord channel and pointing to Pi's brain files.

---

Copy everything inside the code block below:

```json
{
  "name": "Pi",

  "model": "google/gemini-3.1-pro-preview",

  "channels": {
    "discord": {
      "enabled": true,
      "serverId": "${DISCORD_SERVER_ID}",
      "channelId": "${DISCORD_CHANNEL_ID}",
      "intents": [
        "GUILDS",
        "GUILD_MESSAGES",
        "MESSAGE_CONTENT",
        "DIRECT_MESSAGES"
      ]
    }
  },

  "memory": {
    "enabled": true,
    "path": "/home/mhinman1455/.openclaw/memory"
  },

  "context": {
    "soulFile": "/home/mhinman1455/.openclaw/SOUL.md",
    "memoryFile": "/home/mhinman1455/.openclaw/MEMORY.md",
    "discoveryFile": "/home/mhinman1455/.openclaw/discovery.md",
    "planFile": "/home/mhinman1455/.openclaw/plan.md",
    "progressFile": "/home/mhinman1455/.openclaw/progress.md"
  }
}
```

---

## Setting Reference

| Setting | Purpose |
|---------|---------|
| `name` | Pi's identity label within the OpenClaw framework |
| `model` | Sets Gemini 3.1 Pro as the fallback model. The `OPENCLAW_MODEL` env var in Docker takes highest priority, so this is a safety net |
| `channels.discord.enabled` | Activates the Discord integration |
| `channels.discord.serverId` | Reads the server ID from your environment variables — no hardcoding keys in config files |
| `channels.discord.channelId` | Restricts Pi to the designated channel |
| `channels.discord.intents` | The four permissions Pi needs to function in Discord: see servers, read messages, access message content, and receive direct messages |
| `memory.enabled` | Turns on Pi's persistent memory system |
| `memory.path` | Where Pi writes what it learns between sessions |
| `context.soulFile` | Pi's identity, personality rules, and hard guardrails |
| `context.memoryFile` | CT3D long-term context: clients, shop specs, learned preferences |
| `context.discoveryFile` | Pi's task intake log |
| `context.planFile` | Pi's current active execution plan |
| `context.progressFile` | Pi's step-by-step progress tracker |

---

## Configuration Priority Order

OpenClaw evaluates configuration in this order (highest to lowest priority):

```
1. Docker environment variables (docker-compose.yml → environment:)
2. .env file (docker-compose.yml → env_file:)
3. openclaw.json (this file)
4. OpenClaw's internal defaults
```

**This is why `OPENCLAW_MODEL` is set in both places.** The Docker environment variable guarantees Gemini is used even if this file is deleted, reset, or corrupted. The `openclaw.json` setting is the fallback.
