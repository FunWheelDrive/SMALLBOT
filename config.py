from dotenv import load_dotenv
import os

load_dotenv()

FLASK_SECRET_KEY = os.environ.get("FLASK_SECRET_KEY", "dev-secret-key")
SETTINGS_PASSWORD = os.environ.get("SETTINGS_PASSWORD", "bot")
STARTING_BALANCE = float(os.environ.get("STARTING_BALANCE", 1000.00))

API_KEY = os.environ.get("COINEX_API_KEY", "")
API_SECRET = os.environ.get("COINEX_API_SECRET", "")

DATA_DIR = "data"
os.makedirs(DATA_DIR, exist_ok=True)

COINEX_PAIRS = {
    "BTCUSDT": "BTCUSDT",
    "ETHUSDT": "ETHUSDT",
    "SOLUSDT": "SOLUSDT",
    "DOGEUSDT": "DOGEUSDT",
    "AVAXUSDT": "AVAXUSDT",
    "ADAUSDT": "ADAUSDT",
    "LTCUSDT": "LTCUSDT",
    "DOTUSDT": "DOTUSDT",
    "PEPEUSDT": "PEPEUSDT",
    "XRPUSDT": "XRPUSDT",
    "BCHUSDT": "BCHUSDT",
    "TRXUSDT": "TRXUSDT",
    "LINKUSDT": "LINKUSDT",
    "ATOMUSDT": "ATOMUSDT"
}

BOTS = {
    "1.0": {
        "name": "Coinbot 1.0",
        "color": "#06D1BF",
        "data_file": os.path.join(DATA_DIR, "account_1.json"),
        "kill_switch_file": os.path.join(DATA_DIR, "kill_switch_1.json")
    },
    "2.0": {
        "name": "Coinbot 2.0",
        "color": "#FACB39",
        "data_file": os.path.join(DATA_DIR, "account_2.json"),
        "kill_switch_file": os.path.join(DATA_DIR, "kill_switch_2.json")
    },
    "3.0": {
        "name": "Coinbot 3.0",
        "color": "#FF4B57",
        "data_file": os.path.join(DATA_DIR, "account_3.json"),
        "kill_switch_file": os.path.join(DATA_DIR, "kill_switch_3.json")
    }
}

KILL_SWITCH_DELAY = int(os.environ.get("KILL_SWITCH_DELAY", 300))
MAX_STALE_PRICE = int(os.environ.get("MAX_STALE_PRICE", 600))
