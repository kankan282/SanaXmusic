import re

BOT_NAME = "SANA X MUSIC"
TITLE = "『 𝐒𝐀𝐍𝐀 𝐗 𝐌𝐔𝐒𝐈𝐂 』"
LINE = "━━━━━━━━━━━━━━━━━━"

_MD = re.compile(r"([_*\[\]()~`>#+=|{}.!\\-])")


def esc(text) -> str:
    return _MD.sub(r"\\\1", str(text))


def fmt_duration(seconds) -> str:
    try:
        seconds = int(seconds or 0)
    except (TypeError, ValueError):
        return "00:00"
    m, s = divmod(seconds, 60)
    h, m = divmod(m, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m:02d}:{s:02d}"
