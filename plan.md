# 🗺️ PLAN.md — The Vector
**Project Pi | CT3D, LLC**
_Strategic roadmap. Updated each session. Links tasks to architectural goals._

---

## 🔥 Active Work

### Add Brother as Authorized Discord User ✅
**Completed: 2026-03-18**

- [x] Brother DMs Pi-Core on Discord from his account
- [x] Pi sends a pairing code to his DMs
- [x] Owner runs: `docker exec pi openclaw pairing approve discord <CODE>`
- [x] Verify brother can interact in both DMs and server channel

---

### Outer Config Env Var Substitution — Confirm Behavior
- [ ] Test whether OpenClaw actually substitutes `${DISCORD_SERVER_ID}` at runtime or treats it as a literal string
- [ ] If literal: document that IDs must always be hardcoded in outer `openclaw.json`
- [ ] If substituted: revert to env var references and document confirmed behavior

---

### Update Project Documentation Files on Server
- [ ] Sync corrected `openclaw-config.md` to reflect hardcoded IDs (not env var references)
- [ ] Update `SETUP_GUIDE.md` with all lessons learned from Phase 1 deployment

---

## 🏆 UConn AI Pitch Competition — Sprint to April 3

**Application Deadline: April 3, 2026 | Event: May 6, 2026 | Prizes: ~$110K non-cash**
**Sponsor: CTSBDC + AWS + PREDICTif Solutions | Up to 8 finalists selected April 10**

> Pi-Core strategy: pitch as a "Vertical AI / Digital Shop Foreman" for the 3D printing industry — Auto-Quoter, DfAM advisor, and client intake automation. High business impact, practical implementation.

### Week 1 (March 18–24) — Foundation Files & Persona
*High Judge Impact, Low Technical Effort — do these first*

- [x] **Create `system_prompt.txt`** — Digital Shop Foreman persona with DfAM logic and CT3D brand voice
- [x] **Create `pricing_logic.md`** — Auto-Quoter RAG file with material cost, machine time ($5/hr), labor math
- [x] **Create `material_reference.md`** — PLA, PETG, TPU specs for technical advisor skill
- [x] Load all three files into Pi's `/memory` RAG directory on Node B
- [x] Load 76 Bambu Lab PDFs (converted to markdown) into `/memory/library/`
- [x] Update SOUL.md to integrate manufacturing persona elements
- [x] Test Pi in Discord: material question → confirmed RAG retrieval working
- [ ] Test Pi in Discord: request a quote → verify Auto-Quoter math is correct

### Week 2 (March 25–31) — Demo Prep & Application
*High Judge Impact, Medium Technical Effort*

- [ ] **Draft application narrative** — describe Pi-Core's transformation from chatbot → Digital Shop Foreman
- [ ] Capture Discord demo screenshots / short video: quote request → instant response
- [ ] Build CAD-Awareness skill: material recommendation flow for "strong but flexible" type queries
- [ ] Stress-test Auto-Quoter with 3 real CT3D job scenarios
- [ ] Write "Before Pi / After Pi" efficiency comparison for application
- [ ] **Submit application by April 3** via CTSBDC Microsoft Forms link

### Application Resources
- **Apply:** https://forms.office.com/Pages/ResponsePage.aspx?id=fqjxFyUqqk65351DkDSwgPiUOEb5lLRBhuX7fa3ZS9RUMkxaVUU4UFdYT1RBNkxDRDM5OFA1S1VLUyQlQCNjPTEu
- **Info:** https://ctsbdc.uconn.edu/news_events/ai-pitch-competition-applications-open/

---

## 🔭 Future (Phase 2 Skills)

### Phase Gate: All Phase 2 work depends on Phase 1 stability (BUG-001 resolved)

- [ ] **Zoho Inventory** — product catalog, stock levels, order tracking MCP skill
- [ ] **Gmail** — client email monitoring, draft/send, intake triage MCP skill
- [ ] **Stripe** — invoice status, payment confirmation MCP skill
- [ ] **BlogWatcher** — CT3D blog post monitoring and alerting skill
- [ ] **Xweather** — local weather data for scheduling and operations skill

---

## ✅ Completed Plans Archive

| Date | Plan | Outcome |
|------|------|---------|
| 2026-03-17 | Phase 1 Deploy: OpenClaw + Gemini + Discord | ✅ Complete — v1.0.0 operational |
| 2026-03-18 | Add multi-provider API keys | ✅ Complete — with server channel regression |
| 2026-03-18 | Repair inner config corruption | ✅ Complete — DMs restored |
| 2026-03-18 | BUG-001: Discord server channel silence | ✅ Resolved — wrong serverId + missing guilds block in inner config |
| 2026-03-18 | Digital Shop Foreman persona + RAG library | ✅ Complete — v1.1.0 operational |
