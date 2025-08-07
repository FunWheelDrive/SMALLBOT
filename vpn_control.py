import subprocess
import os
import glob
import logging

# Ensure logging matches the project's setup
logging.basicConfig(filename='/home/funwheeldrive/CoinBot3.0/app.log', level=logging.DEBUG, format='%(asctime)s %(levelname)s: %(message)s')

def vpn_is_enabled():
    try:
        # Check if OpenVPN is running
        is_enabled = subprocess.run(["pgrep", "openvpn"], capture_output=True).returncode == 0
        location = "Unknown"

        if is_enabled:
            logging.debug("OpenVPN is running, attempting to retrieve location")
            # Try parsing OpenVPN config files
            config_paths = ["/etc/openvpn/client.conf"] + glob.glob("/etc/openvpn/*.ovpn")
            for config_file in config_paths:
                if os.path.exists(config_file):
                    try:
                        with open(config_file, "r") as f:
                            for line in f:
                                if line.strip().startswith("remote "):
                                    server = line.split()[1]  # e.g., "us1.vpnprovider.com"
                                    # Map server hostname to location
                                    if server.startswith("us"):
                                        location = "United States"
                                    elif server.startswith("eu"):
                                        location = "Europe"
                                    elif server.startswith("jp"):
                                        location = "Japan"
                                    else:
                                        location = server  # Use raw server name
                                    logging.debug(f"Location from config file {config_file}: {location}")
                                    break
                            if location != "Unknown":
                                break
                    except Exception as e:
                        logging.debug(f"Error reading OpenVPN config file {config_file}: {e}")

        logging.debug(f"vpn_is_enabled: returning is_enabled={is_enabled}, location={location}")
        return is_enabled, location
    except Exception as e:
        logging.error(f"Error checking VPN status: {e}")
        return False, "Unknown"

def enable_vpn():
    subprocess.run(["sudo", "systemctl", "start", "openvpn"], check=True)

def disable_vpn():
    subprocess.run(["sudo", "systemctl", "stop", "openvpn"], check=True)