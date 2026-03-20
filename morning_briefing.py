#!/usr/bin/env python3
"""
Pi Morning Briefing — CT3D, LLC
Runs daily at 7:00 AM ET via cron.
Fetches health, tasks, weather, and news — posts a structured Discord embed.
"""

import os
import json
import subprocess
import requests
from datetime import datetime, timezone
import pytz

# ── Config ────────────────────────────────────────────────────────────────────

DISCORD_BOT_TOKEN = os.environ.get("DISCORD_BOT_TOKEN", "")
DISCORD_CHANNEL_ID = os.environ.get("DISCORD_CHANNEL_ID", "1481096320457375784")
NEWS_API_KEY = os.environ.get("NEWS_API_KEY", "")
OPENCLAW_HOME = "/home/mhinman1455/.openclaw"
ET = pytz.timezone("America/New_York")

# ── 1. Pi System Health ───────────────────────────────────────────────────────

def get_pi_health():
    try:
        result = subprocess.run(
            ["docker", "inspect", "pi", "--format",
             "{{.State.Status}}|{{.State.Health.Status}}|{{.State.StartedAt}}"],
            capture_output=True, text=True, timeout=10
        )
        if result.returncode != 0:
            return "❌ Container not found or Docker unreachable."

        parts = result.stdout.strip().split("|")
        state   = parts[0] if len(parts) > 0 else "unknown"
        health  = parts[1] if len(parts) > 1 else "unknown"
        started = parts[2][:19].replace("T", " ") if len(parts) > 2 else "unknown"

        state_icon  = "🟢" if state  == "running" else "🔴"
        health_icon = "✅" if health == "healthy"  else "⚠️"

        return (
            f"{state_icon} Container: **{state}**\n"
            f"{health_icon} Health: **{health}**\n"
            f"🕐 Started: {started} UTC"
        )
    except Exception as e:
        return f"❌ Error: {e}"

# ── 2. Open Tasks ─────────────────────────────────────────────────────────────

def get_open_tasks():
    tasks_path = os.path.join(OPENCLAW_HOME, "PI_TASKS.md")
    try:
        with open(tasks_path) as f:
            lines = f.readlines()

        open_items = []
        current_task = ""
        for line in lines:
            stripped = line.strip()
            if stripped.startswith("### "):
                current_task = stripped.lstrip("# ").split("]")[-1].strip()
            if "- [ ]" in stripped:
                label = stripped.replace("- [ ]", "").strip()[:90]
                open_items.append(f"▫️ {label}")

        if not open_items:
            return "✅ No open tasks."
        return "\n".join(open_items[:10])
    except FileNotFoundError:
        return "⚠️ PI_TASKS.md not found."
    except Exception as e:
        return f"⚠️ Error reading tasks: {e}"

# ── 3. Business Snapshot ──────────────────────────────────────────────────────

def get_business_snapshot():
    snapshot_path = os.path.join(OPENCLAW_HOME, "business_snapshot.md")
    try:
        with open(snapshot_path) as f:
            lines = f.readlines()
        # Strip markdown headers, horizontal rules, and italic descriptor lines
        content_lines = [
            l.rstrip() for l in lines
            if not l.startswith("#")
            and not l.startswith("_")
            and not l.strip() == "---"
        ]
        content = "\n".join(content_lines).strip()
        return content[:900] if content else "No data. Update `business_snapshot.md`."
    except FileNotFoundError:
        return (
            "📋 No snapshot on file.\n"
            "Create `~/.openclaw/business_snapshot.md` to track:\n"
            "active jobs · pending quotes · revenue · follow-ups"
        )
    except Exception as e:
        return f"⚠️ Error: {e}"

# ── 4. Weather — New Britain, CT ──────────────────────────────────────────────

def get_weather():
    try:
        r = requests.get(
            "https://wttr.in/New+Britain,CT?format=j1",
            timeout=10,
            headers={"User-Agent": "Pi-Morning-Briefing/1.0"}
        )
        r.raise_for_status()
        data = r.json()

        cur   = data["current_condition"][0]
        today = data["weather"][0]

        temp_f   = cur["temp_F"]
        feels_f  = cur["FeelsLikeF"]
        desc     = cur["weatherDesc"][0]["value"]
        humidity = cur["humidity"]
        wind_mph = cur["windspeedMiles"]
        high_f   = today["maxtempF"]
        low_f    = today["mintempF"]

        # Sunrise / sunset
        astro    = today.get("astronomy", [{}])[0]
        sunrise  = astro.get("sunrise", "N/A")
        sunset   = astro.get("sunset", "N/A")

        return (
            f"📍 New Britain, CT\n"
            f"🌡️ {temp_f}°F (feels like {feels_f}°F) — {desc}\n"
            f"⬆️ High: {high_f}°F  ⬇️ Low: {low_f}°F\n"
            f"💧 Humidity: {humidity}%  💨 Wind: {wind_mph} mph\n"
            f"🌅 Sunrise: {sunrise}  🌇 Sunset: {sunset}"
        )
    except Exception as e:
        return f"⚠️ Weather unavailable: {e}"

# ── 5. Industry News ──────────────────────────────────────────────────────────

def get_news():
    if not NEWS_API_KEY:
        return "⚠️ NEWS_API_KEY not configured."

    try:
        payload = {
            "apiKey": NEWS_API_KEY,
            "keyword": [
                "Pratt Whitney", "Electric Boat", "Sikorsky", "Hanwha",
                "manufacturing Connecticut", "manufacturing New England",
                "engineering Connecticut", "aerospace northeast"
            ],
            "keywordOper": "OR",
            "lang": "eng",
            "sortBy": "date",
            "sortByAsc": False,
            "articlesCount": 5,
            "resultType": "articles",
            "articlesSortBy": "date",
            "articlesSortByAsc": False,
            "articleBodyLen": 0,
        }

        r = requests.post(
            "https://eventregistry.org/api/v1/article/getArticles",
            json=payload,
            timeout=10,
        )
        r.raise_for_status()
        articles = r.json().get("articles", {}).get("results", [])

        if not articles:
            return "No relevant news found in the last 24 hours."

        lines = []
        for a in articles[:5]:
            title  = (a.get("title") or "No title")[:80]
            source = (a.get("source") or {}).get("title", "Unknown")
            url    = a.get("url", "")
            lines.append(f"• **{title}**\n  _{source}_ — [Read]({url})")

        return "\n".join(lines)
    except Exception as e:
        return f"⚠️ News unavailable: {e}"

# ── 6. Post to Discord ────────────────────────────────────────────────────────

def post_to_discord(health, tasks, snapshot, weather, news):
    now_et   = datetime.now(ET)
    date_str = now_et.strftime("%A, %B %-d, %Y")

    embed = {
        "title":  f"🌅 CT3D Morning Briefing — {date_str}",
        "color":  0x1a73e8,
        "fields": [
            {"name": "⚙️ Pi System Status",          "value": health[:1024],   "inline": False},
            {"name": "📋 Open Tasks",                 "value": tasks[:1024],    "inline": False},
            {"name": "💼 Business Snapshot",          "value": snapshot[:1024], "inline": False},
            {"name": "🌤️ Weather — New Britain, CT", "value": weather[:1024],  "inline": False},
            {"name": "📰 Industry News",              "value": news[:1024],     "inline": False},
        ],
        "footer":    {"text": "Pi-Core · CT3D, LLC · Digital Shop Foreman"},
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }

    url     = f"https://discord.com/api/v10/channels/{DISCORD_CHANNEL_ID}/messages"
    headers = {
        "Authorization": f"Bot {DISCORD_BOT_TOKEN}",
        "Content-Type":  "application/json",
    }

    r = requests.post(url, headers=headers, json={"embeds": [embed]}, timeout=10)
    r.raise_for_status()
    print(f"[{datetime.now()}] Morning briefing posted — HTTP {r.status_code}")

# ── Main ──────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print(f"[{datetime.now()}] Running Pi Morning Briefing...")

    health   = get_pi_health()
    tasks    = get_open_tasks()
    snapshot = get_business_snapshot()
    weather  = get_weather()
    news     = get_news()

    post_to_discord(health, tasks, snapshot, weather, news)
