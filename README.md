# ANB Keepalive

Auto-login script for captive portal networks. Keeps your session alive by automatically re-authenticating after a timeout period.

Built with Selenium to automate the login process on institutional captive portals that require periodic re-authentication.

## Features

- Automatic login to captive portals
- Session keepalive with configurable timeout (default: 5 hours)
- Auto re-login after session expiry
- Live countdown timer in the terminal
- Graceful logout before re-authentication

## Requirements

- Python 3.7+
- Google Chrome browser
- ChromeDriver (matching your Chrome version)

## Installation

```bash
git clone https://github.com/YOUR_USERNAME/anb-keepalive.git
cd anb-keepalive
pip install -r requirements.txt
```

## Usage

Set your credentials as environment variables (never hardcode them):

```bash
export PORTAL_URL="http://192.168.249.1:1000/login?"
export PORTAL_USERNAME="your_username"
export PORTAL_PASSWORD="your_password"
```

Then run the script:

```bash
python anb_keepalive.py
```

To run in headless mode (no browser window), uncomment the `--headless` line in the script.

### Stop the script

Press `Ctrl+C` to stop gracefully.

## Configuration

| Variable           | Default                                | Description              |
|--------------------|----------------------------------------|--------------------------|
| `PORTAL_URL`       | `http://192.168.249.1:1000/login?`     | Captive portal login URL |
| `PORTAL_USERNAME`  | (required)                             | Your portal username     |
| `PORTAL_PASSWORD`  | (required)                             | Your portal password     |

## Disclaimer

This tool is intended for personal use to maintain your own authorised network sessions. Use responsibly and in accordance with your institution's acceptable use policy.

## Licence

MIT
