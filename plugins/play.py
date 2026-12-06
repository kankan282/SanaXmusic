from pyrogram import filters

from config import Config
from core.call import call
from core.clients import bot
from core.downloader import get_stream_info
from core.style import esc, fmt_duration


@bot.on_message(filters.command(["play", "vplay"]))
async def play_cmd(client, message):
    if len(message.command) < 2:
        await message.reply_text(
            "𝗣𝗹𝗲𝗮𝘀𝗲 𝗴𝗶𝘃𝗲 𝗺𝗲 𝘀𝗼𝗺𝗲𝘁𝗵𝗶𝗻𝗴 𝘁𝗼 𝗽𝗹𝗮𝘆 🎵\n\n"
            "𝗘𝘅𝗮𝗺𝗽𝗹𝗲 — /play believer imagine dragons"
        )
        return

    query = message.text.split(None, 1)[1].strip()
    video = message.command[0] == "vplay"
    chat_id = message.chat.id

    status = await message.reply_text("🔎 𝗦𝗲𝗮𝗿𝗰𝗵𝗶𝗻𝗴 𝘆𝗼𝘂𝗿 𝘁𝗿𝗮𝗰𝗸. . .")

    try:
        info = await get_stream_info(query, video=video)
    except Exception as e:
        await status.edit_text(
            f"❌ 𝗖𝗼𝘂𝗹𝗱𝗻'𝘁 𝗳𝗶𝗻𝗱 𝘁𝗵𝗮𝘁 𝘁𝗿𝗮𝗰𝗸!\n\n🛑 𝗘𝗿𝗿𝗼𝗿 — {esc(e)}"
        )
        return

    duration_min = (info["duration"] or 0) / 60
    if duration_min > Config.DURATION_LIMIT_MIN:
        await status.edit_text(
            f"⏳ 𝗧𝗵𝗶𝘀 𝘁𝗿𝗮𝗰𝗸 𝗶𝘀 {duration_min:.0f} 𝗺𝗶𝗻𝘂𝘁𝗲𝘀 𝗹𝗼𝗻𝗴!\n"
            f"🚫 𝗠𝗮𝘅 𝗹𝗶𝗺𝗶𝘁 𝗶𝘀 {Config.DURATION_LIMIT_MIN} 𝗺𝗶𝗻𝘂𝘁𝗲𝘀.\n"
            "𝗣𝗹𝗲𝗮𝘀𝗲 𝗽𝗶𝗰𝗸 𝘀𝗼𝗺𝗲𝘁𝗵𝗶𝗻𝗴 𝘀𝗵𝗼𝗿𝘁𝗲𝗿 🎵"
        )
        return

    track = {
        "url": info["url"],
        "title": info["title"],
        "duration": info["duration"],
        "video": video,
        "requested_by": message.from_user.mention if message.from_user else "someone",
    }

    try:
        state = await call.add_and_play(chat_id, track)
    except Exception as e:
        await status.edit_text(
            "❌ 𝗖𝗼𝘂𝗹𝗱𝗻'𝘁 𝗷𝗼𝗶𝗻 𝘁𝗵𝗲 𝘃𝗼𝗶𝗰𝗲 𝗰𝗵𝗮𝘁!\n\n"
            "✅ 𝗖𝗵𝗲𝗰𝗸 𝗹𝗶𝘀𝘁 —\n"
            "1️⃣ 𝗩𝗼𝗶𝗰𝗲 𝗰𝗵𝗮𝘁 𝗶𝘀 𝗮𝗰𝘁𝗶𝘃𝗲 𝗶𝗻 𝘁𝗵𝗶𝘀 𝗴𝗿𝗼𝘂𝗽\n"
            "2️⃣ 𝗔𝘀𝘀𝗶𝘀𝘁𝗮𝗻𝘁 𝗮𝗰𝗰𝗼𝘂𝗻𝘁 𝗶𝘀 𝗶𝗻 𝘁𝗵𝗲 𝗴𝗿𝗼𝘂𝗽\n"
            "3️⃣ 𝗔𝘀𝘀𝗶𝘀𝘁𝗮𝗻𝘁 𝗵𝗮𝘀 𝗮𝗱𝗺𝗶𝗻 𝗽𝗲𝗿𝗺𝗶𝘀𝘀𝗶𝗼𝗻𝘀\n\n"
            f"🛑 𝗘𝗿𝗿𝗼𝗿 — {esc(e)}"
        )
        return

    kind = "🎥 𝗩𝗶𝗱𝗲𝗼" if video else "🎵 𝗔𝘂𝗱𝗶𝗼"
    title = esc(info["title"])
    duration = fmt_duration(info["duration"])
    requested_by = track["requested_by"]

    if state == "playing":
        await status.edit_text(
            "• ━━━━━━━━━━━━━━━━━ •\n"
            "▶️ 𝗡𝗢𝗪 𝗣𝗟𝗔𝗬𝗜𝗡𝗚\n\n"
            f"🎵 𝗧𝗶𝘁𝗹𝗲 — {title}\n"
            f"🎧 𝗧𝘆𝗽𝗲 — {kind}\n"
            f"⏱ 𝗗𝘂𝗿𝗮𝘁𝗶𝗼𝗻 — {duration}\n"
            f"👤 𝗥𝗲𝗾𝘂𝗲𝘀𝘁𝗲𝗱 𝗯𝘆 — {requested_by}\n\n"
            "• ━━━━━━━━━━━━━━━━━ •"
        )
    else:
        await status.edit_text(
            "➕ 𝗤𝘂𝗲𝘂𝗲𝗱 𝗦𝘂𝗰𝗰𝗲𝘀𝘀𝗳𝘂𝗹𝗹𝘆\n\n"
            f"🎵 𝗧𝗶𝘁𝗹𝗲 — {title}\n"
            f"🎧 𝗧𝘆𝗽𝗲 — {kind}\n"
            f"⏱ 𝗗𝘂𝗿𝗮𝘁𝗶𝗼𝗻 — {duration}\n"
            f"👤 𝗥𝗲𝗾𝘂𝗲𝘀𝘁𝗲𝗱 𝗯𝘆 — {requested_by}\n\n"
            "🎶 𝗨𝘀𝗲 /𝗾𝘂𝗲𝘂𝗲 𝘁𝗼 𝘀𝗲𝗲 𝘁𝗵𝗲 𝗾𝘂𝗲𝘂𝗲"
        )
