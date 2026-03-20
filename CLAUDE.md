# CLAUDE.md — Pi-Core Project Context & Standards
**Project Pi | CT3D, LLC | Lead Architect: Claude Code**

---

## Project Mission

Pi is an autonomous OpenClaw AI agent deployed on a 2013 Mac Pro ("trashcan") running Ubuntu 24.04 Server. Its purpose is to automate CT3D, LLC workflows: client intake, inventory (Zoho), communications (Discord), scheduling, and daily intelligence briefings.

---

## Core Tech Stack

| Layer | Technology |
|-------|-----------|
| Hardware | 2013 Mac Pro 6,1 ("Trashcan") — Node B (Prod) |
| OS | Ubuntu 24.04 Server LTS |
| Container | Docker Engine + Docker Compose v2 |
| Framework | OpenClaw (`ghcr.io/openclaw/openclaw:latest`) |
| Primary Brain | `google/gemini-3.1-pro-preview` |
| Fallbacks | `xai/grok-4` → `anthropic/claude-sonnet-4-6` → `openai/gpt-5.1-codex` |
| Interface | Discord Bot (Pi-Core#2543) |
| Dev Node | MacBook + Claude Code — Node A (Dev) |
| Tailscale IP | `100.113.206.48` — Pi remote SSH from anywhere |

---

## Critical Operational Constraints — Read First

- **Container user:** `uid=1000(node)`. Never mount volumes to `/root/` (mode 700 — inaccessible to node user)
- **Volume mount:** Host `/home/mhinman1455/.openclaw` → Container `/home/node/.openclaw`
- **API key:** Use `GOOGLE_API_KEY` — `GEMINI_API_KEY` is silently ignored
- **Model setting:** `OPENCLAW_MODEL` env var is ignored — set model via CLI only
- **Dual config:** Inner config (`.openclaw/openclaw.json`) is authoritative for model/auth. Outer config (`openclaw.json`) owns channel IDs, context file paths
- **Inner config restriction:** Do NOT add `serverId` or `channelId` to inner config — causes validation failure
- **VPN:** Do not use NordVPN — causes container networking and DNS instability

---

## Steward 2.0 Documentation Framework

Four files track the full project state. Keep them current.

| File | Role | Update When |
|------|------|-------------|
| `progress.md` | Wins, bug fixes, open issues, completed task log | After every session |
| `plan.md` | Active work, upcoming tasks, Phase 2 roadmap | When priorities shift |
| `discovery.md` | Strategic rationale table, technical truths, file locations | After any new hard-won lesson |
| `RESEARCH.md` | API schemas, framework internals, env var requirements, CLI reference | After any API/framework discovery |

---

## Session Start Protocol

**Run QNEW at the start of every session.** In order:

1. Read `CLAUDE.md` — constraints and current state
2. Read `progress.md` — open issues and recent wins
3. Read `plan.md` — active work priorities
4. Read `SOUL.md` — Pi's identity and behavioral guardrails

---

## Q-Workflow Shortcuts

| Command | Action |
|---------|--------|
| **QNEW** | Run Session Start Protocol (read CLAUDE.md → progress.md → plan.md → SOUL.md) |
| **QSYNC** | `rtk docker logs pi` → analyze → update `discovery.md` and `progress.md` |
| **QPLANUP** | Move completed tasks from `plan.md` → `progress.md`; update open issues |
| **QFIX** | Update `discovery.md` (root cause + decision rationale) and `RESEARCH.md` (API/framework quirks) |
| **QSTATUS** | Run full Pi health check (see Pi Diagnostics below) |
| **QDEBUG** | Run targeted debug sequence for active blocker (see Pi Diagnostics below) |
| **QGIT** | `rtk git add <files>` → `rtk git commit -m "..."` → `rtk git push` |

---

## Common Pi Commands

```bash
# Container lifecycle
cd ~/pi-core && docker compose up -d          # Start Pi
cd ~/pi-core && docker compose down           # Stop Pi
cd ~/pi-core && docker compose restart pi     # Restart Pi

# Logs
rtk docker logs pi                            # Compact deduplicated logs
cd ~/pi-core && docker compose logs -f pi     # Live log stream (raw)
cd ~/pi-core && docker compose logs --tail=50 pi  # Last 50 lines

# Model
docker exec pi openclaw config set agents.defaults.model.primary google/gemini-3.1-pro-preview

# Discord pairing
docker exec pi openclaw pairing approve discord <CODE>
docker exec pi openclaw pairing list

# Config repair
docker exec pi openclaw doctor --fix

# Config wizard (adds/changes API keys — restarts required after)
docker exec -it pi openclaw configure

# Env var inspection
docker exec pi env | grep DISCORD
docker exec pi env | grep GOOGLE

# Config inspection
rtk json /home/mhinman1455/.openclaw/openclaw.json
rtk json /home/mhinman1455/.openclaw/.openclaw/openclaw.json
```

---

## Pi Diagnostics (QSTATUS / QDEBUG)

### QSTATUS — Full Health Check
```bash
rtk docker ps                                         # Confirm container running
cd ~/pi-core && docker compose logs --tail=30 pi      # Check startup sequence
docker exec pi env | grep -E "GOOGLE|DISCORD"         # Confirm env vars present
```
Look for: `agent model: google/gemini-3.1-pro-preview`, `gatewayCo​nnected=true`, `logged in to discord`

### QDEBUG — Server Channel Silence (BUG-001)
```bash
cd ~/pi-core && docker compose logs -f pi             # Watch live
# Then @Pi-Core in CT3D-Dashboard — check if any log lines appear
cat /home/mhinman1455/.openclaw/.openclaw/credentials/discord-default-allowFrom.json
cat /home/mhinman1455/.openclaw/openclaw.json | grep -A5 discord
```

---

## Current Project State

> **Live state is tracked in `progress.md` and `plan.md`. This section is a static snapshot — always prefer those files.**

- **Phase 1:** Core Agent + Discord — Operational as of 2026-03-17
- **Active Blocker [BUG-001]:** Discord server channel silent after adding multi-provider API keys. DMs work. Outer config has correct hardcoded IDs. Root cause unresolved.
- **Next Milestone:** Phase 2 — Skills Integration (Zoho Inventory, Gmail, Stripe, BlogWatcher, Xweather)

---

## Pi-Core RTK Cheat Sheet

> RTK (Rust Token Killer) wraps commands for compact, token-efficient output.
> **Golden Rule:** Always prefix with `rtk`. Safe to use on any command — passes through unchanged if no filter exists.

### Docker & Infrastructure — Primary Use
```bash
rtk docker ps                   # Compact container list (85% savings)
rtk docker images               # Compact image list
rtk docker logs pi              # Deduplicated Pi logs
```

### Files & Config Inspection
```bash
rtk ls /home/mhinman1455/.openclaw          # Tree view of Pi's data dir
rtk json /path/to/file.json                 # JSON structure without values
rtk read /path/to/file.md                   # Filtered file reading (60%)
rtk grep "pattern" /path/                   # Search grouped by file (75%)
rtk find "pattern"                          # Find grouped by directory (70%)
```

### Log Analysis
```bash
rtk log <logfile>               # Deduplicated logs with counts
rtk err <cmd>                   # Filter errors only from any command
rtk summary <cmd>               # Smart summary of command output
```

### Git
```bash
rtk git status                  # Compact status (59-80% savings)
rtk git log                     # Compact log
rtk git diff                    # Compact diff (80%)
rtk git add <files>             # Ultra-compact confirmation
rtk git commit -m "..."         # Ultra-compact confirmation
rtk git push                    # Ultra-compact confirmation
```

### Network & API
```bash
rtk curl <url>                  # Compact HTTP response (70%)
rtk env                         # Compact environment variables
```

### Meta
```bash
rtk gain                        # Token savings statistics
rtk gain --history              # Command history with savings
rtk proxy <cmd>                 # Run without filtering (for debugging)
```

**In command chains, always use rtk on each command:**
```bash
# Correct
rtk git add progress.md && rtk git commit -m "update progress" && rtk git push
```

---

## Full RTK Reference

<!-- rtk-instructions v2 -->

### Git (59-80% savings)
```bash
rtk git status | log | diff | show | add | commit | push | pull | branch | fetch | stash | worktree
```
Note: Git passthrough works for ALL subcommands.

### Infrastructure (85% savings)
```bash
rtk docker ps | images | logs <container>
rtk kubectl get | logs
```

### Files & Search (60-75% savings)
```bash
rtk ls <path> | read <file> | grep <pattern> | find <pattern>
```

### Analysis & Debug (70-90% savings)
```bash
rtk err <cmd> | log <file> | json <file> | env | summary <cmd> | diff
```

### Network (65-70% savings)
```bash
rtk curl <url> | wget <url>
```

### GitHub (26-87% savings)
```bash
rtk gh pr view <num> | pr checks | run list | issue list | api
```

### Meta
```bash
rtk gain | gain --history | discover | proxy <cmd> | init | init --global
```

| Category | Typical Savings |
|----------|----------------|
| Infrastructure (Docker) | 85% |
| Tests | 90-99% |
| Git | 59-80% |
| Files | 60-75% |
| Analysis & Debug | 70-90% |
| Network | 65-70% |
| GitHub | 26-87% |

<!-- /rtk-instructions -->
