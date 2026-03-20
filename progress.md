# 📈 PROGRESS.md — The Pulse
**Project Pi | CT3D, LLC**
_Node A = Dev (MacBook, Claude Code) | Node B = Prod (2013 Mac Pro "Trashcan", Ubuntu 24.04 Server LTS)_

---

## 🟢 Recent Wins

---

### v1.1.0 | 2026-03-18 — Digital Shop Foreman + BUG-001 Resolved ✅
**Node A (Dev) + Node B (Prod)**

- **BUG-001 CLOSED** — Discord server channel fully operational. Root causes: wrong Server ID in outer config + missing `guilds` block in inner config. Pi self-diagnosed the fix by reading her own runtime config.
- **Digital Shop Foreman persona deployed** — SOUL.md rewritten with manufacturing identity, DfAM advisor, Auto-Quoter, Material Selector, Technical Troubleshooter, and Client Intake capabilities
- **76 Bambu Lab PDF documents** converted to markdown via `pymupdf4llm` and loaded into `/memory/library/`
- **3 core RAG files created:** `pricing_logic.md`, `material_reference.md`, `bambu_video_library.md`
- **Thought-leak fixed** — Pi was exposing Gemini chain-of-thought reasoning in Discord responses; resolved via SOUL.md hard guardrail
- **UConn AI Pitch Competition sprint added to plan.md** — Application deadline April 3, 2026; ~$110K non-cash prizes
- **RESEARCH.md updated** with correct Server ID, `guilds` block schema, and BUG-001 resolution

---

### v1.0.1 | 2026-03-18 — Multi-Provider Config Run
**Node B (Prod)**

- Added API keys for Grok (`xai/grok-4`), OpenAI (`openai/gpt-5.1-codex`), Anthropic (`anthropic/claude-sonnet-4-6`), and Gemini via `openclaw configure` wizard
- Inner config fallback model chain now set:
  - Primary: `google/gemini-3.1-pro-preview`
  - Fallbacks: `xai/grok-4` → `anthropic/claude-sonnet-4-6` → `openai/gpt-5.1-codex`
- **Regression introduced:** Server channel went silent after configure run
- **Config corruption repaired:** `serverId`/`channelId` incorrectly added to inner config — removed via Python; `openclaw doctor --fix` also run via `docker exec`
- DMs fully restored after repair + restart
- Confirmed Discord allowlist intact: `discord-default-allowFrom.json` contains user ID `659016536358649856`

---

### v1.0.0 | 2026-03-17 — Phase 1 Operational ✅
**Node B (Prod)**

- OpenClaw container deployed and stable on Mac Pro trashcan via Docker Compose v2
- AI model confirmed active: `google/gemini-3.1-pro-preview` (set via CLI)
- Discord bot live and authenticated: Pi-Core#2543
- DMs functional — user `medicmatt241` paired and conversing
- Pi completed autonomous system health check: all subsystems nominal
- All critical bugs from initial deployment resolved

**Bugs Resolved During v1.0.0:**

| Bug | Root Cause | Resolution |
|-----|-----------|------------|
| Pi defaulting to Claude instead of Gemini | `OPENCLAW_MODEL` env var silently ignored by OpenClaw | Set model via CLI: `docker exec pi openclaw config set agents.defaults.model.primary google/gemini-3.1-pro-preview` |
| `mkdir /root/.openclaw` — permission denied | Container user `node` (UID 1000) cannot traverse `/root` (mode 700) | Moved volume mount to `/home/mhinman1455/.openclaw:/home/node/.openclaw` |
| "No API key found for provider google" | OpenClaw requires key registered in its auth store; env var alone is insufficient | Registered key via `docker exec -it pi openclaw configure` → Model section |
| `EACCES: mkdir /home/mhinman1455` inside container | Outer `openclaw.json` used host-side paths; `/home/mhinman1455` does not exist in container | Replaced all host paths in outer config with container-side `/home/node/.openclaw` paths |
| API_KEY_INVALID error | Typo during configure wizard key entry | Re-ran `openclaw configure`, re-entered correct key from Google AI Studio |
| Pi not responding in Discord server channel | `groupPolicy: allowlist` — user not yet paired for group interactions | `docker exec pi openclaw pairing approve discord <CODE>` |
| Stale session paths after volume remount | Session files stored hardcoded absolute paths from prior mount | Deleted sessions: `rm -rf /home/mhinman1455/.openclaw/.openclaw/agents/main/sessions/` |

---

## 🔴 Open Issues

*No critical bugs open as of 2026-03-18.*

---

## 📋 Completed Task Log

| Date | Task | Outcome |
|------|------|---------|
| 2026-03-17 | Phase 1 deployment — OpenClaw + Discord + Gemini | ✅ Complete |
| 2026-03-17 | Volume mount path correction (`/root` → `/home/node`) | ✅ Complete |
| 2026-03-17 | Google API key registration via configure wizard | ✅ Complete |
| 2026-03-17 | Discord user pairing (medicmatt241) | ✅ Complete |
| 2026-03-18 | Multi-provider API key addition via configure wizard | ✅ Complete (with regression) |
| 2026-03-18 | Inner config corruption repair | ✅ Complete |
| 2026-03-18 | BUG-001: Discord server channel silence | ✅ Resolved — wrong serverId + missing guilds block in inner config |
| 2026-03-18 | Digital Shop Foreman persona (SOUL.md rewrite) | ✅ Complete |
| 2026-03-18 | 76 Bambu Lab PDFs → markdown + deployed to Node B memory | ✅ Complete |
| 2026-03-18 | RAG files: pricing_logic.md, material_reference.md, bambu_video_library.md | ✅ Complete |
| 2026-03-18 | Gemini thought-leak fix via SOUL.md hard guardrail | ✅ Complete |
| 2026-03-18 | UConn AI Pitch Competition sprint added to plan.md | ✅ Complete |
