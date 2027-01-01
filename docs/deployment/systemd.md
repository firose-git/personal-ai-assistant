# systemd Service (Linux)

PersonalJarvis includes a systemd unit file for running the API server as a managed background service on Linux. This provides automatic startup on boot, crash recovery, and integration with standard Linux service management tools.

## Prerequisites

Before installing the service, ensure that:

1. PersonalJarvis is installed in a virtual environment at `/opt/personaljarvis/.venv` (or adjust paths accordingly).
2. A dedicated `personaljarvis` system user exists (recommended for security).
3. An inference engine (such as Ollama) is running and accessible.

Create the user and installation directory:

```bash
sudo useradd --system --create-home --home-dir /opt/personaljarvis personaljarvis
sudo -u personaljarvis python3 -m venv /opt/personaljarvis/.venv
sudo -u personaljarvis git clone https://github.com/open-jarvis/OpenJarvis.git /opt/personaljarvis/PersonalJarvis
cd /opt/personaljarvis/PersonalJarvis && sudo -u personaljarvis uv sync --extra server
```

## Installing the Service

The unit binds `0.0.0.0`, so an **API key is required** — and the unit
declares `EnvironmentFile=/etc/personaljarvis/env` (no `-` prefix), so it will
**fail to start** until that file exists with a key. Create it first:

```bash
sudo mkdir -p /etc/personaljarvis
echo "PERSONALJARVIS_API_KEY=$(jarvis auth generate-key)" | sudo tee /etc/personaljarvis/env
sudo chmod 600 /etc/personaljarvis/env
```

Then copy the unit file, reload the daemon, and enable the service:

```bash
sudo cp deploy/systemd/personaljarvis.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable personaljarvis
sudo systemctl start personaljarvis
```

Clients must send `Authorization: Bearer <key>` on `/v1/*` and `/api/*`
requests. (If you instead bind to `127.0.0.1`, the key is optional and you
can drop the `EnvironmentFile` line.)

Verify it is running:

```bash
sudo systemctl status personaljarvis
```

## Service File Reference

The provided unit file at `deploy/systemd/personaljarvis.service`:

```ini
[Unit]
Description=PersonalJarvis API Server
After=network.target

[Service]
Type=simple
User=personaljarvis
WorkingDirectory=/opt/personaljarvis
ExecStart=/opt/personaljarvis/.venv/bin/jarvis serve --host 0.0.0.0 --port 8000
Restart=on-failure
RestartSec=5
Environment=HOME=/opt/personaljarvis

[Install]
WantedBy=multi-user.target
```

### `[Unit]` Section

| Directive     | Value              | Description                                                                 |
|---------------|--------------------|-----------------------------------------------------------------------------|
| `Description` | `PersonalJarvis API Server` | Human-readable name shown in `systemctl status` and logs.              |
| `After`       | `network.target`   | Delays startup until the network stack is available, since the server binds to a network socket and may need to reach a remote engine. |

### `[Service]` Section

| Directive          | Value                                                              | Description                                                                                     |
|--------------------|--------------------------------------------------------------------|-------------------------------------------------------------------------------------------------|
| `Type`             | `simple`                                                           | The process started by `ExecStart` is the main service process. systemd considers the service started immediately. |
| `User`             | `personaljarvis`                                                       | Runs the server as the `personaljarvis` user rather than root, limiting the blast radius of any security issue. |
| `WorkingDirectory` | `/opt/personaljarvis`                                                  | Sets the working directory for the process. This is where PersonalJarvis looks for local files and writes data. |
| `ExecStart`        | `/opt/personaljarvis/.venv/bin/jarvis serve --host 0.0.0.0 --port 8000` | The command to start the server. Uses the full path to the `jarvis` binary inside the virtual environment. |
| `Restart`          | `on-failure`                                                       | Automatically restarts the service if it exits with a non-zero exit code. Does not restart on clean shutdown (`systemctl stop`). |
| `RestartSec`       | `5`                                                                | Waits 5 seconds before attempting a restart, preventing rapid restart loops if the service crashes immediately on startup. |
| `Environment`      | `HOME=/opt/personaljarvis`                                             | Sets the `HOME` environment variable so PersonalJarvis finds its configuration at `~/.personaljarvis/config.toml` (resolving to `/opt/personaljarvis/.personaljarvis/config.toml`). |

### `[Install]` Section

| Directive    | Value               | Description                                                                                 |
|--------------|---------------------|---------------------------------------------------------------------------------------------|
| `WantedBy`   | `multi-user.target` | The service starts when the system reaches multi-user mode (standard boot target for servers). `systemctl enable` creates a symlink under this target. |

## Configuration Options

### Changing the Bind Address and Port

Edit the `ExecStart` line to change the host or port:

```ini
ExecStart=/opt/personaljarvis/.venv/bin/jarvis serve --host 127.0.0.1 --port 9000
```

!!! tip
    Binding to `127.0.0.1` restricts access to localhost only. Use this when running behind a reverse proxy like Nginx or Caddy.

### Setting the Engine and Model

Pass additional flags to `jarvis serve`:

```ini
ExecStart=/opt/personaljarvis/.venv/bin/jarvis serve --host 0.0.0.0 --port 8000 --engine ollama --model qwen3:8b
```

### Adding Environment Variables

Add multiple `Environment` directives or use `EnvironmentFile` for complex configurations:

```ini
[Service]
Environment=HOME=/opt/personaljarvis
Environment=PERSONALJARVIS_ENGINE_DEFAULT=vllm
Environment=PERSONALJARVIS_OLLAMA_HOST=http://localhost:11434
```

Or load from a file:

```ini
[Service]
EnvironmentFile=/opt/personaljarvis/.env
```

### Changing the User

If you prefer a different service user, update both the `User` directive and the paths:

```ini
[Service]
User=myuser
WorkingDirectory=/home/myuser/personaljarvis
ExecStart=/home/myuser/personaljarvis/.venv/bin/jarvis serve --host 0.0.0.0 --port 8000
Environment=HOME=/home/myuser/personaljarvis
```

### Using a Configuration File

Ensure the configuration file exists at the path where `HOME` points:

```bash
sudo -u personaljarvis mkdir -p /opt/personaljarvis/.personaljarvis
sudo -u personaljarvis cp config.toml /opt/personaljarvis/.personaljarvis/config.toml
```

The server reads `~/.personaljarvis/config.toml` on startup, where `~` resolves from the `HOME` environment variable.

## Viewing Logs

PersonalJarvis logs are captured by journald. View them with `journalctl`:

```bash
# View all logs for the service
sudo journalctl -u personaljarvis

# Follow logs in real time
sudo journalctl -u personaljarvis -f

# View logs since the last boot
sudo journalctl -u personaljarvis -b

# View logs from the last hour
sudo journalctl -u personaljarvis --since "1 hour ago"

# View only error-level messages
sudo journalctl -u personaljarvis -p err
```

## Managing the Service

### Start, Stop, and Restart

```bash
# Start the service
sudo systemctl start personaljarvis

# Stop the service
sudo systemctl stop personaljarvis

# Restart the service (stop + start)
sudo systemctl restart personaljarvis

# Reload configuration without full restart (sends SIGHUP)
sudo systemctl reload-or-restart personaljarvis
```

### Check Status

```bash
sudo systemctl status personaljarvis
```

Example output:

```
● personaljarvis.service - PersonalJarvis API Server
     Loaded: loaded (/etc/systemd/system/personaljarvis.service; enabled; preset: enabled)
     Active: active (running) since Fri 2026-02-21 10:00:00 UTC; 2h ago
   Main PID: 12345 (jarvis)
      Tasks: 4 (limit: 4915)
     Memory: 256.0M
        CPU: 1min 23s
     CGroup: /system.slice/personaljarvis.service
             └─12345 /opt/personaljarvis/.venv/bin/python /opt/personaljarvis/.venv/bin/jarvis serve --host 0.0.0.0 --port 8000
```

### Enable and Disable on Boot

```bash
# Enable automatic start on boot
sudo systemctl enable personaljarvis

# Disable automatic start on boot
sudo systemctl disable personaljarvis
```

### Apply Changes After Editing the Unit File

After modifying `/etc/systemd/system/personaljarvis.service`, reload the systemd daemon and restart the service:

```bash
sudo systemctl daemon-reload
sudo systemctl restart personaljarvis
```

## Running Alongside Ollama

If Ollama is also managed via systemd, you can add an ordering dependency so the PersonalJarvis service waits for Ollama to start:

```ini
[Unit]
Description=PersonalJarvis API Server
After=network.target ollama.service
Requires=ollama.service
```

| Directive  | Description                                                              |
|------------|--------------------------------------------------------------------------|
| `After`    | Ensures PersonalJarvis starts after Ollama.                                  |
| `Requires` | If Ollama fails to start, PersonalJarvis will not start either.              |

!!! note
    Use `Wants` instead of `Requires` if you want PersonalJarvis to start even when Ollama is unavailable (for example, if you plan to start Ollama manually later).
