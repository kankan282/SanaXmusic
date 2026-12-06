import os
from dotenv import load_dotenv

load_dotenv()


def _require(name: str) -> str:
    value = os.environ.get(name)
    if not value:
        raise RuntimeError(
            f"Missing required environment variable: {name}. "
            f"Copy .env.sample to .env and fill it in."
        )
    return value


class Config:
    BOT_NAME = "SANA X MUSIC"

    API_ID = int(_require("27927621"))
    API_HASH = _require("215cf515816dd24024bc85b4873afac3")
    BOT_TOKEN = _require("9215188472:AAFbcCY1L2eUDA-Ha2v8GYhwR3KdOlC0bo4")
    SESSION_STRING = _require("1BVtsOIIBu3M7rXlzcOHKos9JuAdBVutKZppIKyrdLCcv00BApPW7vCDk9_I792CH-00tRmAykTUwaIHa9d7mY7xr6hVkU0t4LENfdsp6S6GWywzCCnNotbaBcMJpJkOi_0AWkht9Ed0ObXRdxCXViOd2l5KE3jcmArHOs_rAion-wO_xCl23QPzueLH7kwRfrKjqW7KyZ4sitR3Qufwf1yfpdGF-n9fvF3TvnJhCnPm8p91gkVs1zJpALHMK-1xeywY2XjumXV_O35KAnYtCv83gf_nKPOt2aL3PcK3ZL-qsQOlDF3vNuBiMgdMn8JePiYVBMdsRfw0nexo_-DIGYnEaIJANa0o=")

    OWNER_ID = int(os.environ.get("OWNER_ID", "0"))
    # Safety cap so nobody accidentally streams a 4-hour video forever.
    DURATION_LIMIT_MIN = int(os.environ.get("DURATION_LIMIT_MIN", "60"))
    # Default video quality piped into the voice chat.
    VIDEO_QUALITY = os.environ.get("VIDEO_QUALITY", "SD_480p")
