# Pi — Docker Compose Configuration

## Where to Save This File

Save as: `/home/admin/pi-core/docker-compose.yml`

> This file tells Docker exactly how to run Pi: which image to use, which environment variables to load, which directories to connect, and how to handle networking. Copy everything inside the code block below.

---

```yaml
services:

  pi:
    image: ghcr.io/openclaw/openclaw:latest
    container_name: pi
    restart: unless-stopped

    # Load secret keys from the .env file in the same directory
    env_file:
      - .env

    # These settings are injected directly and take highest priority.
    # They override anything in openclaw.json or the .env file.
    environment:
      - OPENCLAW_MODEL=google/gemini-3.1-pro-preview
      - OPENCLAW_HOME=/home/mhinman1455/.openclaw
      - NODE_OPTIONS=--dns-result-order=ipv4first

    # Maps Pi's brain directory from the server's hard drive into the container.
    # This means Pi's memory survives container restarts and updates.
    volumes:
      - /home/mhinman1455/.openclaw:/home/mhinman1455/.openclaw

    # Use reliable public DNS servers instead of inheriting the host's config.
    # Prevents network resolution errors common in server environments.
    dns:
      - 8.8.8.8
      - 1.1.1.1

    # Exposes Pi's web interface (if available) at http://YOUR_SERVER_IP:3000
    ports:
      - "3000:3000"

    networks:
      - pi-net

networks:
  pi-net:
    driver: bridge
```

---

## Setting Reference

| Setting | Purpose |
|---------|---------|
| `image: ghcr.io/openclaw/openclaw:latest` | Downloads and runs OpenClaw's official container image |
| `container_name: pi` | Names the container "pi" so you can reference it in commands like `docker compose logs -f pi` |
| `restart: unless-stopped` | Pi restarts automatically if it crashes or if the server reboots — but NOT if you manually stop it with `docker compose down` |
| `env_file: .env` | Loads your secret API keys from the `.env` file in the same folder |
| `OPENCLAW_MODEL` | Forces Pi to use Gemini 3.1 Pro. This environment-level setting overrides any model set in `openclaw.json` |
| `OPENCLAW_HOME` | Tells Pi where its brain files live. Must match the volume mount path |
| `NODE_OPTIONS` | Forces all network requests to prefer IPv4 addresses, preventing a common class of connection timeout errors |
| `volumes` | Links Pi's memory directory on your real hard drive to the path inside the container. Without this, Pi would forget everything every time the container restarts |
| `dns` | Hardcodes Google (8.8.8.8) and Cloudflare (1.1.1.1) as DNS resolvers, bypassing any server-level DNS issues |
| `ports: 3000:3000` | Makes Pi's web UI accessible at `http://YOUR_SERVER_IP:3000` from any device on your network |
| `networks: pi-net` | Puts Pi on its own isolated Docker network — good practice for future expansion |

---

## Notes

- **Do not add a `version:` field at the top.** Docker Compose v2 (installed with Docker Engine) no longer requires or recommends it.
- **The `volumes` path must be consistent.** `/home/admin/.openclaw` on the left (your server) maps to `/home/admin/.openclaw` on the right (inside the container). Both should match `OPENCLAW_HOME`.
- **Adding more services in the future** (e.g., a database, a monitoring dashboard): add them as additional entries under `services:` and connect them to `pi-net`.
