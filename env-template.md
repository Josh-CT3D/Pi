# Pi — Environment Variables Template

## Where to Save This File

Save as: `/home/admin/pi-core/.env`

> ⚠️ **This file contains your secret API keys. Treat it like a password.**
> - Never share it with anyone.
> - Never commit it to GitHub or any version control system.
> - Never paste its contents into Discord, email, or any chat.
>
> After creating the file on your server, immediately run:
> ```
> chmod 600 /home/admin/pi-core/.env
> ```
> This locks the file so only the `admin` user can read it.

---

Copy everything below this line into your `.env` file, replacing each `YOUR_..._HERE` placeholder with your real value. Do not add quotes around the values.

```
# ================================================================
# Pi Agent — Environment Variables
# CT3D, LLC
# ================================================================
# HOW TO USE:
#   - Replace every YOUR_..._HERE with your actual key or ID.
#   - Do not wrap values in quotes.
#   - Lines starting with # are comments and are ignored.
# ================================================================


# ----------------------------------------------------------------
# GOOGLE GEMINI API
# ----------------------------------------------------------------
# Where to get it:
#   1. Go to https://aistudio.google.com/
#   2. Sign in with your Google account
#   3. Click "Get API key" → "Create API key"
#   4. Copy the key immediately — you cannot view it again later
#
# What it looks like: AIzaSyAbc123XYZ_your_key_here
# ----------------------------------------------------------------
GEMINI_API_KEY=YOUR_GEMINI_API_KEY_HERE


# ----------------------------------------------------------------
# DISCORD BOT
# ----------------------------------------------------------------
# BOT TOKEN
# Where to get it:
#   1. Go to https://discord.com/developers/applications
#   2. Open your "Pi" application → Bot → Reset Token
#   3. Copy the token immediately — you cannot view it again later
#
# What it looks like: MTI3NTQ4OT...long_string_of_characters
# ----------------------------------------------------------------
DISCORD_BOT_TOKEN=YOUR_DISCORD_BOT_TOKEN_HERE

# SERVER ID (also called Guild ID)
# Where to get it:
#   1. In Discord: Settings → Advanced → enable Developer Mode
#   2. Right-click your server name in the left sidebar
#   3. Click "Copy Server ID"
#
# What it looks like: 1234567890123456789
# ----------------------------------------------------------------
DISCORD_SERVER_ID=YOUR_SERVER_ID_HERE

# CHANNEL ID
# Where to get it:
#   1. In Discord (with Developer Mode on): right-click the channel
#      you want Pi to use → "Copy Channel ID"
#
# What it looks like: 9876543210987654321
# ----------------------------------------------------------------
DISCORD_CHANNEL_ID=YOUR_CHANNEL_ID_HERE


# ----------------------------------------------------------------
# OPENCLAW SETTINGS
# ----------------------------------------------------------------
# Do not change these values unless instructed to.
# These lock Pi to the Gemini 3.1 Pro model and set the correct
# home directory for Pi's brain files.
# ----------------------------------------------------------------
OPENCLAW_MODEL=google/gemini-3.1-pro-preview
OPENCLAW_HOME=/home/admin/.openclaw
```

---

## Variable Quick Reference

| Variable | Where to Get It | Example Format |
|----------|----------------|----------------|
| `GEMINI_API_KEY` | Google AI Studio → Get API Key | `AIzaSyAbc123...` |
| `DISCORD_BOT_TOKEN` | Discord Developer Portal → App → Bot → Reset Token | `MTI3NTQ4...` |
| `DISCORD_SERVER_ID` | Discord → Right-click server (Developer Mode on) | `1234567890123456789` |
| `DISCORD_CHANNEL_ID` | Discord → Right-click channel (Developer Mode on) | `9876543210987654321` |
| `OPENCLAW_MODEL` | Already set — do not change | `google/gemini-3.1-pro-preview` |
| `OPENCLAW_HOME` | Already set — do not change | `/home/admin/.openclaw` |

---

## Verification

After saving your `.env` file, confirm it was written correctly (this shows the file contents without revealing the full key values):

```
grep -o "^[^=]*" /home/admin/pi-core/.env | grep -v "^#" | grep -v "^$"
```

You should see a list of all six variable names. If a variable name is missing, the key was not saved correctly.
