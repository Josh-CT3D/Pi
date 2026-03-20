---
name: Pi-Core Deployment Project
description: CT3D Pi agent build — hardware, OS, stack, decisions, and file locations
type: project
---

Deploying an OpenClaw AI agent named "Pi" on a 2013 Mac Pro "trashcan" running Ubuntu 24.04 Server. Agent uses Google Gemini 2.5 Pro and connects to Discord. Phase 1 complete and running.

**Why:** Automate CT3D, LLC operational workflows — client intake, inventory, communications, scheduling, and daily intelligence briefing.

**Key decisions made:**
- Username: `mhinman1455` (home: `/home/mhinman1455/`) — setup guide says `admin` but actual install used `mhinman1455`
- No NordVPN — skipped due to prior build instability caused by VPN
- Discord included in Phase 1
- Phase 1 is core agent only (no Zoho, Gmail, Stripe, BlogWatcher, Xweather skills yet)
- Agent name: Pi (not Pi-Core)
- AI model set to `google/gemini-2.5-pro` (not 3.1 — that model doesn't exist)

**Stack:**
- OS: Ubuntu 24.04 Server LTS
- Container: Docker Engine + Docker Compose v2
- Framework: OpenClaw (`ghcr.io/openclaw/openclaw:latest`)
- AI Model: `google/gemini-2.5-pro`
- Comms: Discord bot

**OpenClaw config lessons learned (critical):**
- Container runs as `uid=1000(node)` — NOT root
- Volume must mount to `/home/node/.openclaw`, not `/root/.openclaw` (node can't traverse /root/)
- `OPENCLAW_MODEL` env var does NOT work — OpenClaw ignores it
- `GEMINI_API_KEY` does NOT work — must use `GOOGLE_API_KEY`
- Model is set via CLI: `docker exec pi openclaw config set agents.defaults.model.primary google/gemini-2.5-pro`
- The `"model"` field in `openclaw.json` top level is also ignored — only the CLI config command works
- After running CLI command, restart container to apply

**Working docker-compose.yml environment + volumes:**
```yaml
environment:
  - OPENCLAW_HOME=/home/node/.openclaw
  - NODE_OPTIONS=--dns-result-order=ipv4first
volumes:
  - /home/mhinman1455/.openclaw:/home/node/.openclaw
```

**Working .env key names:**
- `GOOGLE_API_KEY` (not GEMINI_API_KEY)
- `DISCORD_BOT_TOKEN`, `DISCORD_SERVER_ID`, `DISCORD_CHANNEL_ID`

**File locations (on server):**
- Docker config: `/home/mhinman1455/pi-core/docker-compose.yml`
- Env vars: `/home/mhinman1455/pi-core/.env`
- OpenClaw config: `/home/mhinman1455/.openclaw/openclaw.json` (mapped to /home/node/.openclaw inside container)
- Pi's identity: `/home/mhinman1455/.openclaw/SOUL.md`
- Pi's memory: `/home/mhinman1455/.openclaw/MEMORY.md`
- Pi's task files: `/home/mhinman1455/.openclaw/discovery.md`, `plan.md`, `progress.md`
- Pi's memory store: `/home/mhinman1455/.openclaw/memory/`

**Project files created (in this repo):**
- `SETUP_GUIDE.md` — master beginner-friendly deployment guide
- `docker-compose.md` — copy-paste docker-compose.yml
- `env-template.md` — copy-paste .env template
- `openclaw-config.md` — copy-paste openclaw.json
- `discovery.md`, `plan.md`, `progress.md` — Pi's operational state files
- `SOUL.md`, `MEMORY.md` — already existed, Pi's brain files

**Additional OpenClaw lessons learned:**
- Sessions directory stores hardcoded paths — if volume mount changes, delete sessions to force recreation: `rm -rf /home/mhinman1455/.openclaw/.openclaw/agents/main/sessions/`
- OpenClaw has TWO config files: outer (`/home/mhinman1455/.openclaw/openclaw.json`) and inner (`/home/mhinman1455/.openclaw/.openclaw/openclaw.json`). Inner is authoritative for model/auth.
- Google API key must be entered via `docker exec -it pi openclaw configure` → Model section. Env var alone is not enough.
- Discord `groupPolicy: allowlist` is set — users must be paired before Pi responds. Pairing: `docker exec pi openclaw pairing approve discord <CODE>`
- **Phase 1 is fully operational as of 2026-03-17.**
- Running `openclaw configure` to add new API keys clears Discord server channel pairing — DMs continue to work but server channel stops
- Inner openclaw.json does NOT accept `serverId` or `channelId` in the discord section — those are outer config only. Adding them breaks Pi entirely (use `docker exec pi openclaw doctor --fix` to repair, or remove manually with Python)
- Pairing data location: `/home/mhinman1455/.openclaw/.openclaw/devices/paired.json`
- Discord allowlist location: `/home/mhinman1455/.openclaw/.openclaw/credentials/discord-default-allowFrom.json`
- Discord pairing data: `/home/mhinman1455/.openclaw/.openclaw/credentials/discord-pairing.json`
- `openclaw doctor --fix` must be run via `docker exec pi openclaw doctor --fix` (not on host)
- **Known open issue (2026-03-18):** Server channel not responding after running configure wizard to add additional API providers (Grok, OpenAI, Claude). DMs work. Root cause not fully resolved — outer config has correct hardcoded serverId/channelId but Pi still does not receive server channel messages. Resume investigation next session.

**How to apply:** When user asks about Pi, the server, deployment steps, or expanding Pi's skills — reference this context. Phase 2 will add skills: Zoho Inventory, Gmail, Stripe, BlogWatcher, Xweather MCP.
