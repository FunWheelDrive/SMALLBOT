from flask import Flask
from config import FLASK_SECRET_KEY
from routes import register_routes
from utils import format_price, format_volume, format_profit
import datetime
import logging

# Import the new unified background watcher starter:
from logic.live_watchers import start_all_watchers
from api.coinex_futures_orders import cancel_all_stop_orders  # For orphan cleanup

logging.basicConfig(
    filename='/home/funwheeldrive/CoinBot3.0/app.log',
    level=logging.DEBUG,
    format='%(asctime)s %(levelname)s: %(message)s'
)

app = Flask(__name__)
app.secret_key = FLASK_SECRET_KEY

# Register filters/globals for templates
app.jinja_env.filters['format_price'] = format_price
app.jinja_env.filters['format_volume'] = format_volume
app.jinja_env.filters['format_profit'] = format_profit
app.jinja_env.globals['datetime'] = datetime

register_routes(app)

# Start all background watcher threads (TP/SL watcher, live P&L reset, orphan cleaner)
start_all_watchers(clean_orphan_stop_orders_func=cancel_all_stop_orders)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
