# 『 𝐒𝐀𝐍𝐀 𝐗 𝐌𝐔𝐒𝐈𝐂 』 — Telegram VC Music Bot 🎧

<p align="center"><b>⚡ Premium Telegram Voice Chat Music Bot • Audio + Video Streaming • Railway Ready ⚡</b></p>

---

A Telegram bot that streams audio **and** video into a group's voice chat,
built on:

- **Pyrogram** — Telegram MTProto client (bot + an "assistant" user account)
- **py-tgcalls (PyTgCalls)** — joins/streams into Telegram group voice chats
- **yt-dlp** — resolves search queries / links to a direct playable stream
- **ffmpeg** — required by pytgcalls under the hood to encode the stream

Telegram bot accounts are *not allowed* to join voice chats directly. That's why
there are two logins here:

- **the bot** (BOT_TOKEN) — what people type commands to
- **the assistant** (SESSION_STRING) — a normal user account that actually sits
  in the voice chat and streams the media

## ✨ Features

- 🎵 `/play` — search & play audio in the voice chat
- 🎥 `/vplay` — play video in the voice chat
- ⏸ `/pause` • ▶️ `/resume` • ⏭ `/skip` • ⏹ `/stop`
- 📜 `/queue` — see what's coming next
- 🎨 Stylish premium UI with banner, buttons & fancy text
- 🐳 Docker + Railway ready (one-click deploy)

## 🚀 Setup

```bash
pip install -r requirements.txt
python generate_session.py
```

1. **API_ID / API_HASH** — from https://my.telegram.org → "API Development Tools".
2. **BOT_TOKEN** — message @BotFather → /newbot.
3. **SESSION_STRING** — run the helper script locally with a *real* Telegram
   account you're comfortable using as the "assistant" (ideally not your main
   personal account):
   Paste the resulting string into `.env`. Keep it secret — it's equivalent to a
   login for that account.

Copy `.env.sample` to `.env` and fill in all four values.

You need **Python 3.10+** and **ffmpeg** installed on the machine.

```bash
sudo apt-get update && sudo apt-get install -y ffmpeg   # Debian/Ubuntu
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python bot.py
```

Then in your group:

1. Add **both** the bot and the assistant account to the group.
2. Start a voice chat.
3. `/play believer imagine dragons` for audio, or `/vplay ...` for video.

Full command list is in `plugins/start.py` (`/start` / `/help`).

## ☁️ Deploy on Railway

This repository is Docker-ready for Railway. Railway will build the included
`Dockerfile` and run `python bot.py`. Add the following variables in the Railway
service settings:

```
API_ID
API_HASH
BOT_TOKEN
SESSION_STRING
OWNER_ID
DURATION_LIMIT_MIN
VIDEO_QUALITY
```

> Never upload `.env` or Telegram session files to GitHub. Generate
> `SESSION_STRING` locally with `generate_session.py`, then store it as a
> Railway variable.

## 🐳 Run with Docker locally

```bash
docker build -t music-bot .
docker run -d --restart unless-stopped --env-file .env --name music-bot music-bot
```

## 📁 Project layout

| Path | Purpose |
| --- | --- |
| `bot.py` | entry point, loads plugins, starts both clients |
| `config.py` | env-var driven settings |
| `core/clients.py` | the two Pyrogram Client singletons (bot + assistant) |
| `core/call.py` | PyTgCalls wrapper: join/stream/pause/skip/leave |
| `core/queue.py` | per-chat FIFO track queue |
| `core/style.py` | SANA X MUSIC brand text + helpers |
| `core/downloader.py` | yt-dlp → direct stream URL resolver |
| `plugins/start.py` | /start, /help, buttons |
| `plugins/play.py` | /play, /vplay |
| `plugins/controls.py` | /pause, /resume, /skip, /stop, /queue |
| `assets/banner.jpg` | SANA X MUSIC banner |
| `deploy/music-bot.service` | example systemd unit for a VPS |
| `Dockerfile` | container build (installs ffmpeg) |

## ⚠️ Hosting notes

Streaming audio *and* video into a voice chat is genuinely CPU-hungry — ffmpeg
has to keep re-encoding a live stream continuously, and the process has to stay
connected 24/7. Railway works great for this; just keep an eye on usage.

---

🎧 **SANA X MUSIC** — made with love for music lovers 💜
