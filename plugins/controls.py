from pyrogram import filters

from core.call import call
from core.clients import bot
from core.style import LINE, TITLE, esc


@bot.on_message(filters.command("pause"))
async def pause_cmd(client, message):
    await call.pause(message.chat.id)
    await message.reply_text("⏸ 𝗣𝗮𝘂𝘀𝗲𝗱! 𝗧𝗮𝗸𝗲 𝗮 𝗯𝗿𝗲𝗮𝗸 🎵")


@bot.on_message(filters.command("resume"))
async def resume_cmd(client, message):
    await call.resume(message.chat.id)
    await message.reply_text("▶️ 𝗥𝗲𝘀𝘂𝗺𝗲𝗱! 𝗘𝗻𝗷𝗼𝘆 𝘁𝗵𝗲 𝗺𝘂𝘀𝗶𝗰 🎵")


@bot.on_message(filters.command("skip"))
async def skip_cmd(client, message):
    await call.skip(message.chat.id)
    await message.reply_text("⏭ 𝗦𝗸𝗶𝗽𝗽𝗲𝗱! 𝗣𝗹𝗮𝘆𝗶𝗻𝗴 𝗻𝗲𝘅𝘁 𝘁𝗿𝗮𝗰𝗸 🎵")


@bot.on_message(filters.command("stop"))
async def stop_cmd(client, message):
    await call.leave(message.chat.id)
    await message.reply_text("⏹ 𝗦𝘁𝗼𝗽𝗽𝗲𝗱 𝗮𝗻𝗱 𝗹𝗲𝗳𝘁 𝘁𝗵𝗲 𝘃𝗼𝗶𝗰𝗲 𝗰𝗵𝗮𝘁 👋")


@bot.on_message(filters.command("queue"))
async def queue_cmd(client, message):
    queue = call.get_queue(message.chat.id)
    if not queue.tracks:
        await message.reply_text(
            "📜 𝗤𝘂𝗲𝘂𝗲 𝗶𝘀 𝗲𝗺𝗽𝘁𝘆 🎧\n𝗨𝘀𝗲 /play 𝘁𝗼 𝗮𝗱𝗱 𝘀𝗼𝗺𝗲 𝗺𝘂𝘀𝗶𝗰!"
        )
        return

    lines = [
        f"➪ {i}. {esc(t['title'])}"
        for i, t in enumerate(queue.tracks, start=1)
    ]
    await message.reply_text(
        f"{TITLE}\n"
        "━━━━━━ 𝐐𝐔𝐄𝐔𝐄 ━━━━━━\n\n"
        + "\n".join(lines)
        + f"\n\n{LINE}\n"
        f"🎶 {len(queue.tracks)} 𝘁𝗿𝗮𝗰𝗸(𝘀) 𝗶𝗻 𝗾𝘂𝗲𝘂𝗲"
    )
