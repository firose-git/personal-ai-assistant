
<div align="center">

# PersonalJarvis

### Personal AI. On Your Personal Devices.

**A private, local-first personal AI assistant — built as a personal fork of Stanford's OpenJarvis.**

<p>
  <a href="https://github.com/firose-git/personal-ai-assistant">
    <img src="https://img.shields.io/badge/GitHub-PersonalJarvis-181717?style=for-the-badge&logo=github" alt="GitHub">
  </a>
  <a href="https://github.com/open-jarvis/OpenJarvis">
    <img src="https://img.shields.io/badge/Based%20on-OpenJarvis-2563EB?style=for-the-badge" alt="OpenJarvis">
  </a>
  <img src="https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
</p>

**Created by Mohamed Firose**

</div>

---

## 🎬 Project Demo

<div align="center">

### Experience PersonalJarvis in Action

<div align="center">

[![▶ WATCH PERSONALJARVIS DEMO](https://img.shields.io/badge/▶_WATCH_PERSONALJARVIS_DEMO-00C853?style=for-the-badge&logo=youtube&logoColor=white)](demo_video.mp4)

</div>


> 📥 **Note:** Click the demo video link above to download the original `demo_video.mp4` file. If you have any questions or need further information about PersonalJarvis, feel free to contact me at **[Email](mailto:mohamedfirose2312@gmail.com)**.


---

## ✨ About PersonalJarvis

**PersonalJarvis** is my personal adaptation of **[OpenJarvis](https://github.com/open-jarvis/OpenJarvis)**, an open-source personal AI research project.

Built upon the upstream local-first AI framework, PersonalJarvis introduces its own project identity, package naming and runtime configuration while retaining the original project's core concepts.

The vision is to create a personal AI experience that brings intelligent assistance, conversational interaction and agent-based capabilities directly to personal devices.

### 🎯 Project Vision

<div align="center">

| | Vision |
|:---:|:---|
| 🧠 | **Personal AI** — Build an intelligent assistant for everyday tasks. |
| 🔒 | **Privacy First** — Keep personal configurations and credentials under your control. |
| 💻 | **Local-First** — Explore AI experiences running on personal devices. |
| 💬 | **Smart Interaction** — Enable natural and intuitive conversations. |
| 🤖 | **Agentic AI** — Support extensible agents and intelligent workflows. |

</div>

> 💡 **Project Note:** PersonalJarvis is an independent personal fork of OpenJarvis. Original research, framework contributions and research results remain attributed to the upstream researchers and maintainers.

---


## 🧠 Key Features

| Feature | Description |
|---|---|
| 💬 AI Chat | Conversational AI experience |
| 🖥️ Local GUI | Browser-based graphical interface |
| 🤖 AI Agents | Multiple agent execution workflows |
| 🧩 Skills | Extend agent capabilities using skills |
| 🔍 Deep Research | Research workflows with citations |
| 🎙️ Voice Support | Speech input and output integrations |
| ⚙️ Flexible Inference | Supported local and cloud inference providers |
| 🔐 Configuration | Environment-based provider configuration |

**Privacy note:** Local application execution does not automatically mean all AI processing is local. Cloud inference providers receive requests through their APIs. Configure a supported local inference engine if you want inference to remain on your device.

---

## 🚀 Installation & Setup

### Requirements

- Python 3.11 or later, within the supported version range of this checkout.
- [uv](https://docs.astral.sh/uv/)
- Node.js 22+ for the browser-based GUI.

### 1. Clone Repository

```powershell
git clone https://github.com/firose-git/personal-ai-assistant.git

cd personal-ai-assistant
```

### 2. Install Dependencies

```powershell
uv sync --extra dev --extra desktop --extra voice --extra inference-google
```

### 3. Configure Environment Variables

Create your local `.env` file:

```powershell
if (-not (Test-Path .env)) {
    Copy-Item .env.example .env
}
```

Add the required provider credentials to `.env`.

Example:

```env
GEMINI_API_KEY=your_api_key_here
```

**Never commit `.env` or expose your API keys publicly.**

### 4. Run PersonalJarvis

Example using Google cloud inference:

```powershell
uv run personaljarvis ask --engine cloud --model gemini-3-flash-preview "Hello"
```

Start interactive chat:

```powershell
uv run personaljarvis chat
```

Start voice chat:

```powershell
uv run personaljarvis chat --voice
```

Start the graphical interface:

```powershell
uv run personaljarvis gui
```

---

## ⚡ Quick Commands

```bash
# Start PersonalJarvis
personaljarvis

# Launch browser GUI
personaljarvis gui

# Initialize a configuration preset
personaljarvis init --preset chat-simple --force

# Start conversational AI
personaljarvis chat

# Ask a question
personaljarvis ask "Hello PersonalJarvis"
```

> Prefix commands with `uv run` if your virtual environment is not activated.

---

## 🤖 Built-in AI Agents

PersonalJarvis includes upstream-derived agent workflows:

| Agent | Execution | Purpose |
|---|---|---|
| `morning_digest` | Scheduled | Daily briefing |
| `deep_research` | On-demand | Multi-step research |
| `monitor_operative` | Continuous | Long-running monitoring |
| `orchestrator` | On-demand | Multi-turn reasoning |
| `native_react` | On-demand | ReAct agent workflow |
| `operative` | Continuous | Persistent agent |
| `native_openhands` | On-demand | Code execution workflows |
| `simple` | On-demand | Lightweight chat |

Refer to the upstream documentation for agent-specific requirements and supported integrations.

---

## 🧩 Skills & Extensions

Skills extend agent capabilities by providing reusable instructions and tool workflows.

Example commands:

```bash
# Install a skill
personaljarvis skill install hermes:arxiv

# Synchronize research skills
personaljarvis skill sync hermes --category research

# Use a skill
personaljarvis ask "Use the code-explainer skill to explain this Python code"
```

Skills can be sourced from supported public repositories, including:

- [Hermes Agent](https://github.com/NousResearch/hermes-agent)
- [OpenClaw Skills](https://github.com/openclaw/skills)
- [Agent Skills Standard](https://agentskills.io/specification)

---

## 🔐 Security & Secret Management

Security is important for a personal AI application.

PersonalJarvis may use API keys, access tokens, OAuth credentials and local configuration files.

These must remain private and must never be pushed to GitHub.

### Recommended `.gitignore`

Add the following to your repository's `.gitignore`:

```gitignore
# =====================================
# Environment Variables & Secrets
# =====================================

.env
.env.*
!.env.example
!.env.template

# API keys and credentials
*.pem
*.key
*.p12
*.pfx
credentials.json
token.json
secrets/
.secrets/

# =====================================
# Python
# =====================================

.venv/
venv/
__pycache__/
*.py[cod]
.pytest_cache/
.mypy_cache/
.ruff_cache/

# =====================================
# Node.js
# =====================================

node_modules/
.next/
dist/
coverage/

# =====================================
# Local Configuration & Runtime
# =====================================

config.local.*
data/
runtime/
logs/

# =====================================
# IDE & Operating System
# =====================================

.vscode/
.idea/
.DS_Store
Thumbs.db
```

### Verify Secret Protection

Run:

```powershell
git status --short
```

Check whether `.env` is tracked:

```powershell
git ls-files .env
```

If the command returns `.env`, remove it from Git tracking:

```powershell
git rm --cached .env
```

Then commit the protection changes:

```powershell
git add .gitignore
git commit -m "chore: protect environment secrets"
```

> **Important:** If API keys were already pushed to GitHub, revoke or rotate them with the provider. `.gitignore` cannot remove secrets from Git history.

---

## 📚 Original Project & Research

PersonalJarvis is based on **OpenJarvis**, the original open-source research project.

<div align="center">

<a href="https://openjarvis.stanford.edu/">
<img src="https://img.shields.io/badge/Official%20Project-OpenJarvis-blue?style=for-the-badge" alt="OpenJarvis">
</a>

<a href="https://arxiv.org/abs/2605.17172">
<img src="https://img.shields.io/badge/Research-Paper-red?style=for-the-badge" alt="Research Paper">
</a>

</div>

| Resource | Link |
|---|---|
| Official Website | [OpenJarvis](https://openjarvis.stanford.edu/) |
| Source Repository | [GitHub](https://github.com/open-jarvis/OpenJarvis) |
| Documentation | [Documentation](https://open-jarvis.github.io/OpenJarvis/) |
| Research Paper | [arXiv](https://arxiv.org/abs/2605.17172) |
| Leaderboard | [Leaderboard](https://open-jarvis.github.io/OpenJarvis/leaderboard/) |
| Development Roadmap | [Roadmap](https://open-jarvis.github.io/OpenJarvis/development/roadmap/) |

---

## 👨‍💻 Developer

<div align="center">

### Mohamed Firose

**Python Full Stack Developer | AI Application Developer | Technology Enthusiast**

Building intelligent applications and exploring the future of AI.

<p>
<a href="https://github.com/firose-git">
<img src="https://img.shields.io/badge/GitHub-firose--git-181717?style=for-the-badge&logo=github" alt="GitHub">
</a>
<a href="mailto:YOUR_EMAIL@example.com">
<img src="https://img.shields.io/badge/Email-Contact-red?style=for-the-badge&logo=gmail&logoColor=white" alt="Email">
</a>
<a href="https://www.instagram.com/YOUR_USERNAME/">
<img src="https://img.shields.io/badge/Instagram-Follow-E4405F?style=for-the-badge&logo=instagram&logoColor=white" alt="Instagram">
</a>
</p>

</div>

---

## ⚖️ Attribution & Disclaimer

PersonalJarvis is an independent personal fork/adaptation of OpenJarvis.

- Not an official OpenJarvis release.
- Not affiliated with or endorsed by the upstream maintainers.
- Original research and research results belong to the original OpenJarvis researchers.
- Upstream source code, contributions and licensing remain subject to the original project's applicable license and notices.

For original research and project information, visit the [OpenJarvis GitHub repository](https://github.com/open-jarvis/OpenJarvis).

---

<div align="center">

### PersonalJarvis

**Personal AI. On Your Personal Devices.**

Made with curiosity by **Mohamed Firose**.

⭐ If you find this project interesting, explore the repository and follow its development.

</div>

