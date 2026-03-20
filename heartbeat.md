# Pi Heartbeat Log
**CT3D, LLC | Node B — Pi-Server**
_Pi's self-reported operational health. Updated by Pi on startup and after each health event._

---

## Current Status

| Field | Value |
|-------|-------|
| Status | UNKNOWN — awaiting first Pi update |
| Last Health Check | — |
| Discord Gateway | — |
| Active Model | — |
| Uptime | — |
| Last Handler Interaction | — |
| Open Issues | — |

---

## Health Check Protocol

When prompted with `health check` or `QHEALTH`, Pi should:

1. Check Discord gateway status (connected / reconnecting / disconnected)
2. Confirm active model (`google/gemini-3.1-pro-preview`)
3. Report container uptime
4. List any active errors from recent session memory
5. Update this file with current status and timestamp

---

## Health Event Log

_Pi appends entries here when health events occur. Most recent first._

| Timestamp | Event | Detail |
|-----------|-------|--------|
| — | — | No events logged yet |

---

## Known Recurring Issues

| Issue | Symptom | Status |
|-------|---------|--------|
| Stale-socket loop | `health-monitor: restarting (reason: stale-socket)` every 10–35 min | Under investigation — see PI_TASKS.md |

---

## Handler Notes

_Matthew can leave notes here for Pi to act on at next startup._

- [ ] *(no notes)*
