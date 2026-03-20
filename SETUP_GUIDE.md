# Pi-Core Setup Guide: OpenClaw + Gemini on a 2013 Mac Pro
### CT3D, LLC — Beginner-Friendly Deployment Guide

---

## What Are We Building?

We're turning a 2013 Mac Pro "trashcan" into a dedicated AI server running **Pi** — your autonomous agent for CT3D, LLC. Pi will:

- Think and reason using **Google's Gemini 3.1 Pro** AI model
- Listen for commands and report back through **Discord**
- Run 24/7 in the background, even when no one is sitting in front of the machine

The system uses **Docker** — think of it as a self-contained box that runs Pi completely independently of the rest of the operating system. If Pi crashes, it restarts itself. If the server reboots, Pi comes back online automatically. Nothing Pi does can break the underlying machine.

---

## What You'll Need Before Starting

- [ ] The 2013 Mac Pro, a monitor, a keyboard, and a mouse (only needed for initial setup)
- [ ] A USB flash drive (8GB or larger — it will be completely erased)
- [ ] A separate computer to download files and create the bootable USB
- [ ] An ethernet cable connected to your router (strongly recommended over Wi-Fi for a server)
- [ ] A Google account (for the Gemini API key)
- [ ] A Discord account with admin access to your server

---

## A Note on This Guide

Commands you need to type look like this:

```
this is a command you type
```

Type them exactly as shown, then press **Enter**. Linux is case-sensitive — `Docker` and `docker` are different things.

When a command starts with `sudo`, it means "run this as administrator." Ubuntu will ask for your password. Nothing will appear on screen as you type the password — this is normal. Just type it and press Enter.

---

## PART 1: Install Ubuntu 24.04 Server on the Mac Pro

Ubuntu is a free, open-source operating system (Linux). We're installing the **Server** version — it has no desktop or graphical interface, just the raw power needed to run services like Pi efficiently. All interaction is through the command line (text commands).

### Step 1.1 — Download Ubuntu 24.04 Server

On your separate computer, go to:

> https://ubuntu.com/download/server

Download **Ubuntu Server 24.04 LTS**. The file will be an `.iso` (around 2GB). "LTS" means Long-Term Support — it receives security updates for 5 years.

### Step 1.2 — Create a Bootable USB Drive

You need to write the Ubuntu image onto the USB drive so the Mac Pro can start from it.

**On a Mac:** Download [Balena Etcher](https://etcher.balena.io/). Open it → "Flash from file" → select the Ubuntu `.iso` → select your USB drive → click **Flash**.

**On Windows:** Download [Rufus](https://rufus.ie/). Open it → select your USB drive → select the Ubuntu `.iso` → click **Start**.

> ⚠️ This erases everything on the USB drive. Make sure nothing important is on it first.

### Step 1.3 — Boot the Mac Pro from USB

1. Plug the USB drive into any USB port on the Mac Pro.
2. Turn on (or restart) the Mac Pro while **holding the Option (⌥) key** immediately after you hear the startup chime.
3. A boot picker screen will appear showing available drives. Select the USB drive (it may show as **"EFI Boot"** or your drive's name).
4. Press **Enter**.

> **Tip:** If the Mac Pro boots straight into macOS and skips the picker, try again and hold Option more quickly after pressing the power button.

### Step 1.4 — Install Ubuntu Server

The text-based installer will guide you through. Use these settings:

| Prompt | What to Choose |
|--------|----------------|
| Language | English |
| Keyboard layout | English (US) |
| Type of install | **Ubuntu Server** (not minimized) |
| Network connections | Select your ethernet port — leave DHCP enabled |
| Configure storage | **Use an entire disk** (this erases macOS — this is intentional) |
| Storage configuration | Confirm the disk and proceed |
| Your name | `CT3D Admin` |
| Your server's name | `pi-server` |
| Username | `admin` |
| Password | Choose something strong — **write it down and keep it safe** |
| SSH Setup | ✅ **Install OpenSSH server** — this is critical, do not skip |
| Featured server snaps | Skip — press Done without selecting anything |

When the installer asks you to confirm erasing the disk, select **Continue**.

Installation takes 5–15 minutes. When it says **"Installation complete!"**, select **Reboot Now**. Remove the USB drive when the screen goes black and before it starts booting again.

### Step 1.5 — First Login

After reboot, the Mac Pro will show a plain text prompt. Type your credentials:

```
login: admin
password: (the password you set — nothing appears on screen as you type)
```

You're in. You'll see a command prompt that looks like: `admin@pi-server:~$`

---

## PART 2: Prepare the System

### Step 2.1 — Find the Server's IP Address

This is the address you'll use to connect to Pi's server from other computers on your network.

```
ip addr show | grep "inet "
```

Look for a line like `inet 192.168.1.XX/24`. The IP address is everything before the `/` — for example, `192.168.1.42`. **Write this down.** You'll need it throughout the setup.

### Step 2.2 — (Optional but Recommended) Connect Remotely via SSH

From this point on, you can do everything from your regular computer's terminal instead of sitting in front of the Mac Pro. On your other computer, open a terminal and type:

```
ssh admin@192.168.1.XX
```

Replace `192.168.1.XX` with your server's actual IP. Type `yes` if asked to confirm the connection, then enter your password.

### Step 2.3 — Update the System

This downloads and installs all the latest security patches. Always do this first on a new install.

```
sudo apt update && sudo apt upgrade -y
```

> **What this does:** `apt` is Ubuntu's package manager — like an App Store, but free and text-based. `update` refreshes the list of available software. `upgrade -y` installs all updates, and `-y` means "answer yes to all prompts automatically."

This may take a few minutes. You'll see a lot of text scrolling by — this is normal.

### Step 2.4 — Install Essential Tools

```
sudo apt install -y curl git ca-certificates gnupg
```

> **What this does:** Installs small utility programs we need: `curl` downloads files from the internet, `git` manages code versions, `ca-certificates` and `gnupg` handle security verification for software downloads.

---

## PART 3: Install Docker

Docker is the platform that runs Pi in its own isolated container. We also need Docker Compose, which reads our configuration files and handles starting Pi up correctly.

### Step 3.1 — Add Docker's Official Repository

Ubuntu's built-in Docker package is often outdated. We add Docker's own software source to get the current version.

```
sudo install -m 0755 -d /etc/apt/keyrings
```
```
curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo gpg --dearmor -o /etc/apt/keyrings/docker.gpg
```
```
sudo chmod a+r /etc/apt/keyrings/docker.gpg
```
```
echo \
  "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.gpg] https://download.docker.com/linux/ubuntu \
  $(. /etc/os-release && echo "$VERSION_CODENAME") stable" | \
  sudo tee /etc/apt/sources.list.d/docker.list > /dev/null
```
```
sudo apt update
```

> Run each block one at a time, pressing Enter after each. Wait for each one to finish before typing the next.

### Step 3.2 — Install Docker

```
sudo apt install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
```

This downloads Docker and all its components. It may take a minute or two.

### Step 3.3 — Let Your User Run Docker Without `sudo`

By default, only the system administrator can run Docker commands. This lets the `admin` user run Docker directly.

```
sudo usermod -aG docker admin
```

**You must log out and back in for this to take effect:**

```
exit
```

Log back in (or reconnect via SSH), then verify Docker installed correctly:

```
docker --version
```
```
docker compose version
```

Both commands should print a version number. If they do, Docker is ready.

### Step 3.4 — Enable Docker to Start on Boot

This ensures Pi comes back online automatically if the server is ever power-cycled or rebooted.

```
sudo systemctl enable docker
sudo systemctl enable containerd
```

---

## PART 4: Get Your API Keys

Pi needs two keys to function: one to use Google's Gemini AI, and one to connect to your Discord server. These are like secure passwords that identify Pi to those external services.

> ⚠️ **Security Rule:** Never share these keys. Never paste them into a Discord message, a GitHub file, an email, or anywhere else. We store them in a protected file that never leaves your server.

### Step 4.1 — Get Your Gemini API Key

1. Go to **Google AI Studio**: https://aistudio.google.com/
2. Sign in with your Google account.
3. Click **"Get API key"** in the left sidebar.
4. Click **"Create API key"** → **"Create API key in new project"**.
5. Copy the key that appears. It looks like: `AIzaSyAbc123XYZ...`
6. **Save it immediately** — a password manager or piece of paper in your desk. You will not be able to view it again after closing this window.

### Step 4.2 — Create Your Discord Bot

**A. Create the Application:**

1. Go to: https://discord.com/developers/applications
2. Click **"New Application"** (top right).
3. Name it `Pi`. Click **Create**.

**B. Create the Bot User:**

1. In the left sidebar, click **"Bot"**.
2. Under the bot's username, click **"Reset Token"** → **"Yes, do it!"**.
3. Copy the token that appears. It looks like: `MTI3NTQ4...ABCDEF`
4. **Save it immediately** — same rules apply. You cannot see it again.

**C. Enable Privileged Gateway Intents (Critical — do not skip):**

Without this step, Pi will show as "Online" in Discord but will be completely deaf — it cannot read any messages.

Still in the **Bot** section, scroll down to **"Privileged Gateway Intents"** and enable all three:

- ✅ **Presence Intent**
- ✅ **Server Members Intent**
- ✅ **Message Content Intent**

Click **"Save Changes"**.

**D. Invite Pi to Your Discord Server:**

1. In the left sidebar, click **"OAuth2"** → **"URL Generator"**.
2. Under **Scopes**, check: `bot` and `applications.commands`
3. Under **Bot Permissions**, check:
   - `Read Messages / View Channels`
   - `Send Messages`
   - `Read Message History`
4. Copy the generated URL at the bottom of the page and open it in your browser.
5. Select your Discord server from the dropdown and click **Authorize**.

**E. Get Your Server ID and Channel ID:**

1. In Discord, go to **User Settings → Advanced** and turn on **Developer Mode**.
2. Right-click your server name in the left sidebar → **"Copy Server ID"**. Paste it somewhere safe.
3. Right-click the channel you want Pi to use → **"Copy Channel ID"**. Paste it somewhere safe.

---

## PART 5: Set Up Pi's Files

Now we create the directory structure and configuration files on the server.

### Step 5.1 — Create the Directory Structure

```
mkdir -p /home/admin/pi-core
```
```
mkdir -p /home/admin/.openclaw/memory
```

> **What this does:** `mkdir -p` creates a folder, and any parent folders needed. `/home/admin/pi-core/` will hold Pi's Docker configuration. `/home/admin/.openclaw/` is Pi's "brain" — where its identity, memory, and config live. Folders starting with `.` are hidden by default (a convention for config directories in Linux).

### Step 5.2 — Create the Environment Variables File

This file holds your secret API keys. We create it directly on the server.

```
nano /home/admin/pi-core/.env
```

> **What this does:** `nano` is a simple text editor built into Linux. It opens a blank file in your terminal window.

Inside nano, type or paste the contents from **`env-template.md`** (in this project folder), replacing each placeholder with your real values.

When you're done:
- Press **Ctrl + X** to exit
- Press **Y** to confirm you want to save
- Press **Enter** to keep the filename

Now lock the file so only your user can read it:

```
chmod 600 /home/admin/pi-core/.env
```

> `chmod 600` means "give the owner read and write access, give nobody else any access." This is a basic but important security step.

### Step 5.3 — Create the Docker Compose File

```
nano /home/admin/pi-core/docker-compose.yml
```

Paste the contents from **`docker-compose.md`** (in this project folder). Save and exit with Ctrl+X → Y → Enter.

### Step 5.4 — Create Pi's OpenClaw Configuration

```
nano /home/admin/.openclaw/openclaw.json
```

Paste the contents from **`openclaw-config.md`** (in this project folder). Save and exit.

### Step 5.5 — Upload Pi's Brain Files

Pi's identity and memory files need to be placed in `/home/admin/.openclaw/`. You have two options:

**Option A — Copy via SCP (from your other computer):**

Open a terminal on your other computer, navigate to the folder containing these project files, and run:

```
scp SOUL.md admin@192.168.1.XX:/home/admin/.openclaw/SOUL.md
scp MEMORY.md admin@192.168.1.XX:/home/admin/.openclaw/MEMORY.md
scp discovery.md admin@192.168.1.XX:/home/admin/.openclaw/discovery.md
scp plan.md admin@192.168.1.XX:/home/admin/.openclaw/plan.md
scp progress.md admin@192.168.1.XX:/home/admin/.openclaw/progress.md
```

Replace `192.168.1.XX` with your server's actual IP address.

**Option B — Create manually with nano:**

For each file, run `nano /home/admin/.openclaw/FILENAME.md`, paste the contents from the corresponding file in this project, and save.

### Step 5.6 — Verify the File Structure

Run this to confirm all files are in place:

```
find /home/admin/pi-core /home/admin/.openclaw -type f | sort
```

You should see:

```
/home/admin/.openclaw/MEMORY.md
/home/admin/.openclaw/SOUL.md
/home/admin/.openclaw/discovery.md
/home/admin/.openclaw/openclaw.json
/home/admin/.openclaw/plan.md
/home/admin/.openclaw/progress.md
/home/admin/pi-core/.env
/home/admin/pi-core/docker-compose.yml
```

If anything is missing, go back and create it before proceeding.

---

## PART 6: Launch Pi

### Step 6.1 — Navigate to the Project Folder

All Docker Compose commands must be run from the folder containing `docker-compose.yml`.

```
cd /home/admin/pi-core
```

### Step 6.2 — Pull Pi's Container Image

This downloads Pi's software from the internet. Run this once before the first launch (and whenever you want to update Pi).

```
docker compose pull
```

This may take 2–5 minutes. You'll see a progress indicator.

### Step 6.3 — Start Pi

```
docker compose up -d
```

> **What this does:** `up` starts all services defined in `docker-compose.yml`. `-d` means "detached" — Pi runs in the background and the command returns immediately. Pi is now running even if you close the terminal.

### Step 6.4 — Watch Pi's Startup Logs

```
docker compose logs -f pi
```

> `logs` shows Pi's output. `-f` means "follow" — it streams new lines in real time. Look for messages like `"Gateway connected"`, `"Discord: Ready"`, or `"Listening..."`. Press **Ctrl+C** to stop watching (Pi keeps running).

### Step 6.5 — Confirm Pi is Running

```
docker compose ps
```

The `Status` column should say **`running`**. If it says `Exited`, check the logs for an error message and refer to the troubleshooting table below.

---

## PART 7: Test Pi in Discord

Go to your Discord server and navigate to the channel you invited Pi to. Type:

```
@Pi Hello! Are you online?
```

Pi should respond within a few seconds. If it does — **you're done. Pi is live.**

### Troubleshooting

| Symptom | Most Likely Cause | Fix |
|---------|------------------|-----|
| Pi doesn't appear online in Discord | Wrong `DISCORD_BOT_TOKEN` in `.env` | Re-check the token in `/home/admin/pi-core/.env` |
| Pi shows online but ignores all messages | Privileged Gateway Intents not enabled | Discord Developer Portal → Bot → Enable all 3 intents → Save |
| Container exits immediately on startup | Invalid or missing API key | Check `.env` for typos; make sure no key is still a placeholder |
| "Cannot find model" or similar error | Wrong model string | Confirm `OPENCLAW_MODEL=google/gemini-3.1-pro-preview` in `.env` |
| Pi responds but uses wrong AI model | Config file overriding Docker env | Delete `/home/admin/.openclaw/openclaw.json` and restart (Docker env takes priority) |
| DNS resolution errors in logs | Network config issue | Check `dns:` block in `docker-compose.yml` is set to `8.8.8.8` and `1.1.1.1` |

---

## PART 8: Maintenance

### View Pi's Live Logs

```
cd /home/admin/pi-core && docker compose logs -f pi
```

### Restart Pi

```
cd /home/admin/pi-core && docker compose restart pi
```

### Stop Pi Completely

```
cd /home/admin/pi-core && docker compose down
```

### Start Pi After a Stop

```
cd /home/admin/pi-core && docker compose up -d
```

### Update Pi to the Latest Version

```
cd /home/admin/pi-core
docker compose pull
docker compose up -d
```

### Rotate API Keys (Important Security Practice)

If a key is ever compromised, or just as routine maintenance every few months:

1. Generate a new key at Google AI Studio or the Discord Developer Portal.
2. Edit the `.env` file:
   ```
   nano /home/admin/pi-core/.env
   ```
3. Replace the old key with the new one. Save and exit.
4. **Fully stop and restart Pi** (a simple restart is NOT enough — Pi caches credentials in memory):
   ```
   cd /home/admin/pi-core
   docker compose down
   docker compose up -d
   ```

### Check Pi's Resource Usage

```
docker stats pi
```

Shows Pi's live CPU and memory usage. Press **Ctrl+C** to exit.

### Edit Pi's Identity (SOUL.md)

```
nano /home/admin/.openclaw/SOUL.md
```

After editing, restart Pi to load the new identity:

```
cd /home/admin/pi-core && docker compose restart pi
```

### Edit Pi's Long-Term Memory (MEMORY.md)

```
nano /home/admin/.openclaw/MEMORY.md
```

---

## Quick Reference Card

| Task | Command |
|------|---------|
| See Pi's live logs | `cd ~/pi-core && docker compose logs -f pi` |
| Restart Pi | `cd ~/pi-core && docker compose restart pi` |
| Full stop | `cd ~/pi-core && docker compose down` |
| Start Pi | `cd ~/pi-core && docker compose up -d` |
| Check Pi's status | `cd ~/pi-core && docker compose ps` |
| Update Pi | `cd ~/pi-core && docker compose pull && docker compose up -d` |
| Watch resource usage | `docker stats pi` |
| Edit environment variables | `nano ~/pi-core/.env` |
| Edit Pi's soul | `nano ~/.openclaw/SOUL.md` |
| Edit Pi's memory | `nano ~/.openclaw/MEMORY.md` |
| Find server IP address | `ip addr show \| grep "inet "` |
| Connect remotely (from another computer) | `ssh admin@YOUR_SERVER_IP` |

---

## Full Filesystem Map

```
/home/admin/
├── pi-core/                         ← Docker project folder
│   ├── docker-compose.yml           ← Defines how Pi runs in Docker
│   └── .env                         ← Secret API keys (never share this file)
│
└── .openclaw/                       ← Pi's brain
    ├── openclaw.json                ← Pi's core configuration
    ├── SOUL.md                      ← Pi's identity, personality, and hard rules
    ├── MEMORY.md                    ← Pi's long-term memory about CT3D
    ├── discovery.md                 ← Pi's task intake log
    ├── plan.md                      ← Pi's active execution plan
    ├── progress.md                  ← Pi's progress tracker
    └── memory/                      ← Pi's persistent memory store (auto-managed)
```

---

*Guide Version 1.0 — CT3D, LLC — March 2026*
