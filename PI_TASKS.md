# PI_TASKS.md — Pi's Operational To-Do List
**CT3D, LLC | Updated: 2026-03-20**
_Active tasks, troubleshooting queue, and recurring duties. Pi reads this on startup._

---

## 🔴 Active Troubleshooting

### [BUG-002] Discord WebSocket Stale-Socket Loop
**Priority: High | Opened: 2026-03-20**

**Symptom:** `health-monitor: restarting (reason: stale-socket)` fires every 10–35 minutes. Pi reconnects each time but is unavailable during the restart window. Root cause: Discord requires a WebSocket heartbeat every ~41 seconds; OpenClaw appears to be missing heartbeat sends after extended uptime.

**Investigation Steps:**
- [ ] Check current OpenClaw version: `docker exec pi openclaw --version`
- [ ] Pull latest OpenClaw image: `docker pull ghcr.io/openclaw/openclaw:latest`
- [ ] If update available: `cd ~/pi-core && docker compose down && docker compose pull && docker compose up -d`
- [ ] Monitor logs for 45+ minutes after update — confirm stale-socket events stop
- [ ] If issue persists: inspect inner config for any `keepAlive` or `heartbeat` settings
- [ ] If issue persists: check Pi server resource usage (`free -h`, `top`) for memory pressure causing heartbeat thread starvation

**Resolution Criteria:** Pi maintains `gatewayConnected=true` for 60+ minutes without a health-monitor restart.

---

## 🟡 Pending Tasks

### [TASK-001] Test Auto-Quoter in Discord
**Priority: Medium | Target: Week of 2026-03-24**

Send a sample quote request in the CT3D-Dashboard channel. Verify Pi:
- Asks for all required inputs (material, quantity, quality tier, deadline)
- Applies pricing from `pricing_logic.md` correctly
- Returns a structured quote with line items

### [TASK-002] Outer Config Env Var Substitution Test
**Priority: Low**

Confirm whether OpenClaw substitutes `${DISCORD_SERVER_ID}` at runtime or treats it as a literal string. Result should be documented in `discovery.md`.

### [TASK-003] Update SETUP_GUIDE.md
**Priority: Low**

Reflect all Phase 1 lessons learned: hardcoded IDs, guilds block requirement, volume mount path, configure wizard side effects.

### [TASK-004] UConn AI Pitch Application — Draft Narrative
**Priority: High | Deadline: 2026-04-03**

Draft application narrative describing Pi-Core's transformation from chatbot → Digital Shop Foreman. Include:
- Before/After efficiency comparison
- Auto-Quoter and DfAM capabilities as key differentiators
- CT3D business impact framing for judges

---

## 🔁 Recurring Duties

| Frequency | Task | Instructions |
|-----------|------|-------------|
| Daily 7:00 AM ET | Morning Briefing | `morning_briefing.py` runs via cron — posts CT3D Morning Briefing embed to #ct3d-dashboard |
| On startup | Read `PI_TASKS.md` | Check for new tasks from Handler. Acknowledge any open high-priority items. |
| On startup | Update `heartbeat.md` | Log current status, gateway state, active model, uptime |
| On request | `health check` / `QHEALTH` | Run full health check and update `heartbeat.md` |
| Weekly | Self-Correction Audit | Review mistakes, patterns, knowledge gaps per SOUL.md Evolution Protocol |

---

## ✅ Completed Tasks

| Date | Task | Outcome |
|------|------|---------|
| 2026-03-18 | BUG-001: Discord server channel silence | Resolved — wrong serverId + missing guilds block in inner config |
| 2026-03-18 | Deploy Digital Shop Foreman persona | Complete — SOUL.md rewritten, RAG library loaded |
| 2026-03-18 | Load 76 Bambu Lab PDFs to memory/library/ | Complete |
| 2026-03-18 | Create pricing_logic.md, material_reference.md | Complete |
| 2026-03-20 | Restore Tailscale connectivity | Complete — systemctl enable tailscaled |
