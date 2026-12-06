import os

from pyrogram import filters
from pyrogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from core.clients import bot
from core.style import BOT_NAME, LINE, TITLE

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BANNER = os.path.join(BASE_DIR, "assets", "banner.jpg")

WELCOME = (
    "𝐇𝐞𝐲 {mention} 👋\n\n"
    "𝐖𝐞𝐥𝐜𝐨𝐦𝐞 𝐭𝐨 『 𝐒𝐀𝐍𝐀 𝐗 𝐌𝐔𝐒𝐈𝐂 』 🎧\n"
    "━━━ 𝐏𝐫𝐞𝐦𝐢𝐮𝐦 𝐕𝐨𝐢𝐜𝐞 𝐂𝐡𝐚𝐭 𝐌𝐮𝐬𝐢𝐜 𝐁𝐨𝐭 ━━━\n\n"
    "🎵 /play — play audio in voice chat\n"
    "🎥 /vplay — play video in voice chat\n"
    "📜 /help — view all commands\n\n"
    "💡 Add me to your group, start a voice chat & enjoy nonstop music!"
)

HELP = (
    f"{TITLE}\n"
    "━━━━━ 𝐂𝐎𝐌𝐌𝐀𝐍𝐃𝐒 ━━━━━\n\n"
    "🎵 /play <query> — play or queue audio\n"
    "🎥 /vplay <query> — play or queue video\n"
    "⏸ /pause — pause the stream\n"
    "▶️ /resume — resume playback\n"
    "⏭ /skip — skip to next track\n"
    "⏹ /stop — stop & leave voice chat\n"
    "📜 /queue — show queued tracks\n\n"
    f"{LINE}\n"
    f"🎧 Powered by {TITLE}"
)

ABOUT = (
    f"{TITLE}\n"
    "━━━━━━ 𝐀𝐁𝐎𝐔𝐓 ━━━━━━\n\n"
    f"🎧 𝐍𝐚𝐦𝐞 — {BOT_NAME}\n"
    "⚡ 𝐄𝐧𝐠𝐢𝐧𝐞 — Pyrogram + PyTgCalls\n"
    "🎬 𝐒𝐭𝐫𝐞𝐚𝐦𝐢𝐧𝐠 — YouTube via yt-dlp\n"
    "🌐 𝐇𝐨𝐬𝐭𝐢𝐧𝐠 — Railway (Docker)\n"
    "🪄 𝐅𝐞𝐚𝐭𝐮𝐫𝐞𝐬 — Audio & Video VC streaming, queue, inline controls\n\n"
    f"{LINE}\n"
    "💫 Made with love for music lovers!"
)


def main_buttons(username: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        [
            [
                InlineKeyboardButton(
                    "➕ 𝗔𝗱𝗱 𝗺𝗲 𝘁𝗼 𝘆𝗼𝘂𝗿 𝗴𝗿𝗼𝘂𝗽",
                    url=f"https://t.me/{username}?startgroup=true",
                )
            ],
            [
                InlineKeyboardButton("📚 𝗛𝗲𝗹𝗽", callback_data="sana_help"),
                InlineKeyboardButton("🎧 𝗔𝗯𝗼𝘂𝘁", callback_data="sana_about"),
            ],
        ]
    )


@bot.on_message(filters.command("start"))
async def start_cmd(client, message):
    me = await client.get_me()
    mention = message.from_user.mention if message.from_user else "there"
    await message.reply_photo(
        BANNER,
        caption=WELCOME.format(mention=mention),
        reply_markup=main_buttons(me.username or "bot"),
    )


@bot.on_message(filters.command("help"))
async def help_cmd(client, message):
    await message.reply_text(HELP)


@bot.on_callback_query(filters.regex("^sana_help$"))
async def help_cb(client, query):
    await query.answer("SANA X MUSIC • Commands")
    await query.message.reply_text(HELP)


@bot.on_callback_query(filters.regex("^sana_about$"))
async def about_cb(client, query):
    await query.answer(f"{BOT_NAME} • Premium VC Music Bot")
    await query.message.reply_text(ABOUT)
