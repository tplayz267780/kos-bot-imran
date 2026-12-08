# ═══════════════════════════════════════════════════════════════════
#  config.py — KOS ENGINE BOT (Python)
# ═══════════════════════════════════════════════════════════════════

import os
from urllib.parse import quote


def _env(name: str, default: str = "") -> str:
    """Read a setting from the environment (Render -> Environment), else use default."""
    value = os.environ.get(name)
    return value if value not in (None, "") else default


def _env_id_list(name: str, default: str) -> list:
    raw = _env(name, default)
    return [int(part.strip()) for part in raw.split(",") if part.strip().lstrip("-").isdigit()]


BOT_TOKEN      = _env("BOT_TOKEN")                                  # REQUIRED — Render -> Environment
ADMIN_ID       = int(_env("ADMIN_ID", "0"))                         # Primary admin (auto-backups, alerts)
ADMIN_IDS      = _env_id_list("ADMIN_IDS", _env("ADMIN_ID", "0"))   # Every admin (comma separated)
ADMIN_USERNAME    = _env("ADMIN_USERNAME", "kosengine")   # shown as @handle in support messages
ADMIN_PIN         = _env("ADMIN_PIN", "change-this-pin")            # Web panel PIN
PANEL_PIN         = _env("PANEL_PIN", ADMIN_PIN)                    # phpweb.php PIN

# ── Bot & Admin Panel Branding ─────────────────────────────────────
BOT_NAME           = _env("BOT_NAME", "KOS Engine")        # Bot display name (bot messages + admin panel)
ADMIN_PANEL_NAME   = _env("ADMIN_PANEL_NAME", "Admin Console")  # Admin panel subtitle / tagline
# Built-in brand mark (KOS "King of Shots" badge on transparent) — override with PANEL_LOGO_URL.
_LOGO_DATA_URI = (
    "data:image/png;base64,"
    "iVBORw0KGgoAAAANSUhEUgAAAQAAAAEACAMAAABrrFhUAAADAFBMVEVfl2FZJCWSZmahnprclFovEA6Wamd2jYiW"
    "LByiZVq4lpWpssbhtpfj89VzUCxjSj5zS0pcdl27WTCzxrvBFRvMpaTIop3uvMDcwr3wzLJzR0ezfoKsgn7wuLg4"
    "ZzWid3SqqlWtkpDNbUb9oTzgxsQOgmhoPT1BJiZyJRt/AH9ZX4xCijpVqqp//3+qVaqkfYGZmZmq/6q/wMDCeDn/"
    "qv///8wAAAD8/PwDAgIXFhYqKChKR0c3NjZqZ2htAgJSAwNYVlbr6Oh4dnaKh4ePAQIvAwTY1tbKx8ipp6eXlpW4"
    "trb///+oAgTnp6vq2dfmh41EOzrqtbcmGhlkWlrnZ3HTh4yEenqinJvmlJp/f3/VlpnFu7rnnKJCQT3QZ27pWWMk"
    "IRzme4Pmc3zq4dzVt7UJZ07PR1BwKCpiYF3jycdwFRaqqqrPdHpSFRZiXWGDfYGyR05CPkHapabKqKfqychQJiew"
    "Jy7TfIP/AAD/f3/OVFwJWkPi3uAuAQGzVVjQOkXZubf/qqohHiGyiInSXGPCvsATeQhvNTWDgX0IVjyNaGq6lJL1"
    "pkxuSEi1Z2zJKDGNSEqnd3ajoJ7DwL2xdnbPqqkOclhuODiwPEQQSjawFBquNDrnUlz3mzl9e4GVZ2lOFxWqVVXC"
    "mZminqDTs6/vmEgQaQiMWlquhYTZnaI+PUCvGyOvhYbdxcMzRTluHCJ2SEeLJimLNTWKWFiSVljwKDweHSDKMzwU"
    "ggkyWUimd3e8lZXxLEPjSlQEeWJmKivpM0lUKCleXWCLFhiFSkubdHGdnKHe3eDq1dIqZVKXZWWzXWKwiIm/v7/c"
    "wb0WOCZHCAl/AAB6VVLShkzrqmkaJRiPPEG/f3/BmpnSravU5tDz2LD//6oXRgcnWRRPHSBzPEN4hXukbXDEGSMl"
    "dRgueipYGSNTJyleYmBoNzd4ppKNKBOeoaK0lZPGnJzHop/EoZ7LpKbdw8Ld4eHsx5riwb7//wAaOg0cVhUgSxE+"
    "QEEoUzMmZRI1hC9eNjZXYlx4g98HAAABAHRSTlP/H1/x/yA0////o////yT/Sv////9qpfG1/x//YwT/hgN6//+m"
    "/1OT/wL//wMCA08FA///AwUA/v////////////7///////7///8B///2/////////////wL//v/////////8sP//"
    "///T/wP/////////k/H///8BAv///hL//8oD/2z//v//////b///////Tv///6z/K/////////9LFwNv/5j//0dT"
    "/////8///yr//zL///////9xh////yf/Gv//MEr//9v/OP+LBMz/FgIq/////wSMzP//A////yr/Sf///xkn/xz/"
    "//9YqG6Lc7X//8cB/////////yf/M7nM3wAAPEBJREFUeNrtfQdgW9d1Np29m9km3X/bf+8F3Encd6/w3r2PNgoD"
    "FVAKYcq/pC1KMknTkhwpkWxZsiJZrhzNOIlbLznxiLcdJ7bTJrbjkb3TjD+7aXbTNqN7nHPfA/BAgiRIgpJj+1qW"
    "OIF3vnv2PefcgdyTfA08BcBTADwFwFMAPAXAqVjDHxnK5YY+sn3bkxSAi1ofDQ0NP/kA2DaUu/zS47t2Hb/2gwkI"
    "F217UgEA1F5byvsVbDi+5/0JIzx5ABjKXX08yLdX6aObD+/ELz95APj5/Oy1YfMDpwSBgVNC/31Bfu7acDi3/UnC"
    "ATt35but0lWnAIFTAMBw7v2lrgDkN1x98qXgFADw/3OX5udZ1z4pABjKXTcfABueDDpgW27nhvkAKF1/0rXAyQfg"
    "mtzTxloUB7CyCNyXcZGfqAAMbbu/Ra/lRnOTAeCGJzIA27YN/fpFF4HHO94kN8qbyKogajPBK4Z+ZXjbExCA7UMZ"
    "T3/nY01yuTZOayvCjBlIwgKIEIefOAC0uPrq6294xebjH20pAG11bKXVUQuAxp7D720Ly6YnBAAQ+ebuuu/+V4zv"
    "2vBYqUPjBUB+GJpYhtkvljZ89LrNv/b1y09LnKYnAgcc3jWP56e4UFJwHs791lhpy082f/0kRIirDcDw0DOvC+Yz"
    "+zyOrTFhNwASbhi/PPdff8YBWMDtAwLzQioW5udFKL/l+tXmgYHVpv/++akDGVBGM77QT2z4zipnDFcXgP+Wu2rH"
    "AtQ5nQcZYHKBH8lft8osMLC6+z+/249LmDiOlSDhAj8z9qzVDQ9WGYDxheiPuY2C0EnhFvqpzavLAqsJwEW5Pd3E"
    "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"
    "FABPAfCkXv8KUbuZQdBUddwAAAAASUVORK5CYII="
)
ADMIN_PANEL_LOGO_URL = _env("PANEL_LOGO_URL", _LOGO_DATA_URI)  # Admin panel logo

# ── Intro / Welcome ────────────────────────────────────────────────
# Intro video and welcome message are now set dynamically via admin
# commands (/setvideo, /setwelcome) and stored in data/intro_video.json
# and data/intro_welcome.json. No hardcoded tutorial link needed.

# ── Telegram Channel for Bot Data Backup (set channel_id or leave empty to use admin) ──
BACKUP_CHANNEL_ID      = None        # Private channel ID for bot data backup (e.g., -100123456789)
BACKUP_INTERVAL_SECONDS = 3600    # Send backup zip every 300 seconds (5 minutes)
BOT_STATUS_ENABLED    = True        # Bot ON/OFF status

ADMIN_PORT     = int(_env("PORT", "3000"))   # Render sets PORT itself; 3000 locally

# ── PayTM Payment API ──────────────────────────────────────────────
# ── PayTM auto-deposit API: paytm.anujbots.xyz ──────────────────────
#   /qr.php      -> {"success": true, "order_id": "ORD_..", "qr_url": "https://..png"}
#   /verify.php  -> {"status": "TXN_SUCCESS", "amount": "1.00", "paytm_reference": ".."}
# verify.php needs your PayTM merchant KEY, so it is read from the environment
# only. Never put it in GitHub - it can be used against your merchant account.
API_MID             = _env("API_MID")             # PayTM merchant id
UPI_ID              = _env("UPI_ID")              # the UPI id that receives money
PAYTM_MERCHANT_KEY  = _env("PAYTM_MERCHANT_KEY")  # PayTM secret key (needed to verify)
PAYTM_API_BASE      = _env("PAYTM_API_BASE", "https://paytm.anujbots.xyz").rstrip("/")
PAYTM_MERCHANT_NAME = _env("PAYTM_MERCHANT_NAME", BOT_NAME)

QR_API_URL     = _env("QR_API_URL",
                      f"{PAYTM_API_BASE}/qr.php?upi={quote(UPI_ID)}&name={quote(PAYTM_MERCHANT_NAME)}"
                      if UPI_ID else "")
VERIFY_API_URL = _env("VERIFY_API_URL",
                      f"{PAYTM_API_BASE}/verify.php?merchantid={quote(API_MID)}&merchantkey={quote(PAYTM_MERCHANT_KEY)}"
                      if API_MID and PAYTM_MERCHANT_KEY else "")

# Automatic PayTM payment worker settings (India)
PAYMENT_QR_EXPIRY_SECONDS = max(60, int(_env("PAYMENT_QR_EXPIRY_SECONDS", "300")))
PAYMENT_CHECK_INTERVAL_SECONDS = max(1, int(_env("PAYMENT_CHECK_INTERVAL_SECONDS", "2")))
PAYMENT_HTTP_TIMEOUT_SECONDS = max(2.0, float(_env("PAYMENT_HTTP_TIMEOUT_SECONDS", "8")))
PAYMENT_MAX_AMOUNT = float(_env("PAYMENT_MAX_AMOUNT", "100000"))

# ── Auto-Promo Threshold ───────────────────────────────────────────
PROMO_THRESHOLD = 5000   # ₹ total spend to trigger promo request

# ── Day plans (internal_id -> display label) ──────────────────────
DAY_PLANS = {"1": "1", "3": "3", "7": "7", "15": "15", "30": "30"}

# ── Games ──────────────────────────────────────────────────────────
# NOTE: FREE FIRE removed. 8 BALL POOL is included but hidden by default
# (see POOL_8BALL_ENABLED below). Enable it from the admin panel Settings page.
GAMES = ["CARROM", "8 BALL POOL"]

# ── 8 Ball Pool Toggle ─────────────────────────────────────────────
# When False, the 8 BALL POOL game button is hidden from the bot keyboard
# and users cannot purchase 8 BALL POOL keys.  Set to True (or toggle from
# the admin panel → Settings) to show/enable it.
POOL_8BALL_ENABLED = False

# ── Purchase mode (single mode only) ──────────────────────────────
MODES = ["Normal"]

# ── Default Pricing (INDIA / INR)  {plan: {days: {game: price}}} ─────────
# These prices are in INR (₹). Used by India users.
DEFAULT_PRICES = {
    "Normal": {
        "bronze":  {"1":{"CARROM":100,"8 BALL POOL":0,},"3":{"CARROM":200,"8 BALL POOL":0,},"7":{"CARROM":320,"8 BALL POOL":0,},"15":{"CARROM":600,"8 BALL POOL":0,},"30":{"CARROM":800,"8 BALL POOL":0,}},
        "silver":  {"1":{"CARROM": 95,"8 BALL POOL":0,},"3":{"CARROM":190,"8 BALL POOL":0,},"7":{"CARROM":300,"8 BALL POOL":0,},"15":{"CARROM":570,"8 BALL POOL":0,},"30":{"CARROM":760,"8 BALL POOL":0,}},
        "gold":    {"1":{"CARROM": 90,"8 BALL POOL":0,},"3":{"CARROM":180,"8 BALL POOL":0,},"7":{"CARROM":280,"8 BALL POOL":0,},"15":{"CARROM":540,"8 BALL POOL":0,},"30":{"CARROM":720,"8 BALL POOL":0,}},
        "diamond": {"1":{"CARROM": 85,"8 BALL POOL":0,},"3":{"CARROM":170,"8 BALL POOL":0,},"7":{"CARROM":260,"8 BALL POOL":0,},"15":{"CARROM":510,"8 BALL POOL":0,},"30":{"CARROM":680,"8 BALL POOL":0,}},
        "vip":     {"1":{"CARROM": 75,"8 BALL POOL":0,},"3":{"CARROM":150,"8 BALL POOL":0,},"7":{"CARROM":230,"8 BALL POOL":0,},"15":{"CARROM":450,"8 BALL POOL":0,},"30":{"CARROM":600,"8 BALL POOL":0,}},
    },
}

# ── Default Pricing (BANGLADESH / BDT)  {plan: {days: {game: price}}} ──────
# Separate, independent price table in BDT (৳). Admin can edit from panel.
# These are display-only defaults; saved to prices_bd.json at runtime.
DEFAULT_PRICES_BD = {
    "Normal": {
        "bronze":  {"1":{"CARROM":30,"8 BALL POOL":0,},"3":{"CARROM":60,"8 BALL POOL":0,},"7":{"CARROM":100,"8 BALL POOL":0,},"15":{"CARROM":180,"8 BALL POOL":0,},"30":{"CARROM":250,"8 BALL POOL":0,}},
        "silver":  {"1":{"CARROM":28,"8 BALL POOL":0,},"3":{"CARROM":55,"8 BALL POOL":0,},"7":{"CARROM":90,"8 BALL POOL":0,},"15":{"CARROM":160,"8 BALL POOL":0,},"30":{"CARROM":230,"8 BALL POOL":0,}},
        "gold":    {"1":{"CARROM":26,"8 BALL POOL":0,},"3":{"CARROM":50,"8 BALL POOL":0,},"7":{"CARROM":85,"8 BALL POOL":0,},"15":{"CARROM":150,"8 BALL POOL":0,},"30":{"CARROM":210,"8 BALL POOL":0,}},
        "diamond": {"1":{"CARROM":24,"8 BALL POOL":0,},"3":{"CARROM":45,"8 BALL POOL":0,},"7":{"CARROM":75,"8 BALL POOL":0,},"15":{"CARROM":135,"8 BALL POOL":0,},"30":{"CARROM":190,"8 BALL POOL":0,}},
        "vip":     {"1":{"CARROM":20,"8 BALL POOL":0,},"3":{"CARROM":40,"8 BALL POOL":0,},"7":{"CARROM":65,"8 BALL POOL":0,},"15":{"CARROM":120,"8 BALL POOL":0,},"30":{"CARROM":170,"8 BALL POOL":0,}},
    },
}

# ═══════════════════════════════════════════════════════════════════
#  COUNTRY CONFIGURATION — Multi-country support (India + Bangladesh)
# ═══════════════════════════════════════════════════════════════════
# Each country has its own currency symbol, payment method, and price file.
# Users pick their country on first /start; it's stored in their user record.
DEFAULT_COUNTRY = "IN"   # fallback if somehow unset

COUNTRIES = {
    "IN": {
        "code":        "IN",
        "name":        "India",
        "flag":        "🇮🇳",
        "currency":    "INR",
        "symbol":      "₹",
        "payment":     "UPI (PayTM Auto)",
        "prices_file": "prices.json",          # uses DEFAULT_PRICES
        "prices_key":  "IN",
    },
    "BD": {
        "code":        "BD",
        "name":        "Bangladesh",
        "flag":        "🇧🇩",
        "currency":    "BDT",
        "symbol":      "৳",
        "payment":     "bKash / Nagad (Manual)",
        "prices_file": "prices_bd.json",        # uses DEFAULT_PRICES_BD
        "prices_key":  "BD",
    },
}

# ── Bangladesh Manual Payment Numbers ───────────────────────────────────────
# Shown to BD users when they tap Add Funds. They send a screenshot after paying.
BKASH_NUMBER   = "01530071470"   # bKash number
NAGAD_NUMBER   = "01530071470"   # Nagad number
BKASH_TYPE     = "Personal"      # Personal / Merchant
NAGAD_TYPE     = "Personal"      # Personal / Merchant

# ── Live Currency Rates (admin-panel editable) ────────────────────────────────
# These are the DEFAULT rates. The admin panel can override them at runtime
# by writing to data/settings.json under the "rates" key.  The bot re-reads
# that file on every call to get_rates() so changes take effect immediately.
#   1 BDT ≈ ₹0.77 INR  (RATE_BDT_TO_INR)
#   1 INR ≈ ৳1.29 BDT  (RATE_INR_TO_BDT)
# When admin manually credits a BD user, they enter BDT and it's converted
# using ADMIN_BDT_TO_INR_RATE (how many BDT = ₹1, i.e. ~1.30).
RATE_INR_TO_BDT       = 1.29
RATE_BDT_TO_INR       = 0.77
ADMIN_BDT_TO_INR_RATE = 1.30   # BDT per ₹1, used when admin credits BD users

DEFAULT_UI_CONFIG = {"display_days": {"1": "1", "3": "3", "7": "7", "15": "15", "30": "30"}}

# ── BD Screenshot Approval: admin message keyboard callback prefix ──────────
# When a BD user sends a payment screenshot, the bot forwards it to the admin
# with inline Accept/Reject buttons. These prefixes are matched in bot.py.
BD_SS_ACCEPT  = "bdss_accept_"    # + record_id
BD_SS_REJECT  = "bdss_reject_"    # + record_id

# ── Default Button Colors (main keyboard buttons) ──────────────────
# style values: "primary" (blue), "success" (green), "danger" (red), "defeat" (grey)
DEFAULT_BUTTON_COLORS = {
    "buy_1":  "primary",   # Buy 1 Day
    "buy_3":  "primary",   # Buy 3 Day
    "buy_7":  "success",   # Buy 7 Day
    "buy_15": "success",   # Buy 15 Day
    "buy_30": "danger",    # Buy 30 Day
    "add_funds":     "primary",  # Add Funds
    "balance":       "primary",  # Balance
    "get_files":      "danger",   # Get Files
    "stock":         "danger",   # Stock
    "my_purchases":  "danger",   # My Purchases
    "support":       "success",  # Support
}

# ── Default Button Emoji IDs (custom premium emoji per keyboard button) ──
# Each value is a Telegram custom emoji ID string.
# Set to "" (empty) to show no custom emoji on that button.
# Admin panel → Button Colors page lets you change these at runtime.
DEFAULT_BUTTON_EMOJIS = {
    "buy_1":         "6010270937876797046",   # key
    "buy_3":         "6010270937876797046",   # key
    "buy_7":         "6010270937876797046",   # key
    "buy_15":        "6010270937876797046",   # key
    "buy_30":        "6010270937876797046",   # key
    "add_funds":     "6179183793945974209",   # add / plus
    "balance":       "6010592910100141348",   # balance / wallet
    "get_files":      "6154221701719660181",   # file / folder
    "my_purchases":  "6010486661199172320",   # history / chart
    "support":       "6154631793787015439",   # megaphone / support
    "stock":         "5193119316362404475",   # stock / box
}

# ═══════════════════════════════════════════════════════════════════
#  PREMIUM EMOJIS — Telegram custom emoji IDs (used by bot.py)
# ═══════════════════════════════════════════════════════════════════
PREMIUM_EMOJIS = {
    "crown": "6010403703905850569", "star": "6010545532315899289",
    "fire": "6010104739822310292", "check": "6267225207560214192",
    "cross": "5210952531676504517", "gift": "6154314868150243661",
    "tada": "6240085923397114865", "megaphone": "6154631793787015439",
    "point_right": "6010132648519799470", "point_left": "6010132648519799470",
    "chart": "6010486661199172320", "gear": "6010365092149858918",
    "eyes": "5210956306952758910", "forbidden": "5260293700088511294",
    "clock": "6267229004311303657", "medal": "6154668507167461992",
    "diamond": "6152311210072085345", "rocket": "6010104739822310292",
    "alert": "6010395333014592220", "pin": "6154635564768300782",
    "thumbsup": "5337080053119336309", "balance": "6010592910100141348",
    "wallet": "6010254256223819273", "vip": "6154611916678369390",
    "bronze": "6265004494719816749", "silver": "5447203607294265305",
    "gold": "5453902265922376865", "carrom": "6154306875216106278",
    "pool": "6154680857434911101", "freefire": "6154244782873907170",
    "key": "6010270937876797046", "menu": "6010165951696213151",
    "back": "6010132648519799470", "confirm": "6267225207560214192",
    "cancel": "5210952531676504517", "add": "6010272028798489865",
    "search": "5231012545799666522", "refresh": "5375338737028841420",
    "settings": "6010365092149858918", "user": "6010482465016123577",
    "support": "6154631793787015439", "stock": "5193119316362404475",
    "purchase": "6154668949549092628", "history": "6010486661199172320",
    "cart": "6154203907670151815", "game": "6154202232632906098",
    "carrom_game": "6312244221533232166",
    "pool_game": "6273610402295192079",
    "freefire_game": "6221756527691173256",
    "warning": "6010395333014592220", "info": "6010395333014592220",
    "lock": "5260293700088511294", "online": "6267225207560214192",
    "offline": "5210952531676504517", "video": "6010545532315899289",
    "link": "6010132648519799470", "folder": "6154221701719660181",
    "upi": "6010254256223819273", "calendar": "6267229004311303657",
    "lightbulb": "6010545532315899289", "question": "6010395333014592220",
    "point_down": "6010132648519799470",
    "kuro": "6298302482812511500",
}

# Default fallback emoji ID (used when a key is not found in PREMIUM_EMOJIS)
DEFAULT_EMOJI_ID = "6010545532315899289"

# ── Default Button Normal (Unicode) Emojis ─────────────────────────
# A normal Unicode emoji shown BEFORE the button label text when enabled.
# Leave empty ("") to show no normal emoji on that button by default.
# Admin panel → Normal Emojis page lets you change these at runtime.
DEFAULT_BUTTON_NORMAL_EMOJIS = {
    "buy_1":         "",
    "buy_3":         "",
    "buy_7":         "",
    "buy_15":        "",
    "buy_30":        "",
    "add_funds":     "➕",
    "balance":       "💰",
    "get_files":     "📁",
    "stock":         "📦",
    "my_purchases":  "📜",
    "support":       "🎧",
}

# ── Default Button Normal Emoji Enable/Disable ─────────────────────
# When True, the normal emoji for that button is shown. When False it is hidden.
DEFAULT_BUTTON_NORMAL_EMOJI_ENABLED = {
    "buy_1":         False,
    "buy_3":         False,
    "buy_7":         False,
    "buy_15":        False,
    "buy_30":        False,
    "add_funds":     False,
    "balance":       False,
    "get_files":     False,
    "stock":         False,
    "my_purchases":  False,
    "support":       False,
}


