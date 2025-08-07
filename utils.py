from datetime import datetime
from zoneinfo import ZoneInfo
import subprocess

def pretty_now():
    try:
        return datetime.now(ZoneInfo("America/Edmonton")).strftime('%Y-%m-%d %H:%M:%S %Z')
    except:
        return datetime.now().strftime('%Y-%m-%d %H:%M:%S')

def format_price(price):
    try:
        price = float(price)
        if price >= 1000:
            return f"${price:,.0f}"
        elif price >= 1:
            return f"${price:,.2f}"
        elif price >= 0.01:
            return f"${price:,.4f}"
        elif price > 0:
            return f"${price:,.8f}"
        else:
            return "$0.00"
    except Exception:
        return "--"

def format_volume(volume):
    try:
        volume = float(volume)
        if volume >= 1000:
            return f"{volume:,.0f}"
        elif volume >= 1:
            return f"{volume:,.2f}"
        elif volume >= 0.01:
            return f"{volume:,.4f}"
        elif volume > 0:
            return f"{volume:,.6f}"
        else:
            return "0.00"
    except Exception:
        return "--"

def format_profit(profit):
    if profit in [None, '', 'None', 'null', 'NaN']:
        return "0.00"
    try:
        profit_float = float(profit)
        abs_profit = abs(profit_float)
        if abs_profit >= 1000:
            return f"{profit_float:+,.0f}"
        elif abs_profit >= 1:
            formatted = f"{profit_float:+,.2f}"
            return formatted.replace(".00", "")
        elif abs_profit >= 0.01:
            formatted = f"{profit_float:+,.4f}"
            return formatted.rstrip("0").rstrip(".")
        else:
            formatted = f"{profit_float:+,.6f}"
            return formatted.rstrip("0").rstrip(".")
    except Exception:
        return "--"

