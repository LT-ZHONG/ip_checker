# IP Checker

English | [简体中文](README-CN.md)

A lightweight command-line tool for checking an IPv4 address's reputation and purity: it looks up geolocation, ISP/ASN, proxy and hosting attributes via ip-api.com, checks common DNSBL blacklists, and outputs a 0–100 cleanliness score.

**Welcome, developers from all over the world!** Contributions, issues, and ideas are warmly welcome — whether it's a new blacklist source, better scoring, or a translation.

## Requirements

- Python 3.8+
- Dependencies: `dnspython`, `requests`

## Installation

```bash
git clone git@github.com:LT-ZHONG/ip_checker.git
cd ip_checker
python3 -m venv .venv
source .venv/bin/activate
pip install dnspython requests
```

## Usage

```bash
# Check the current public IP
python main.py

# Check a specific IPv4 address
python main.py 1.1.1.1
```

## What it checks

- **IP attributes** (via [ip-api.com](http://ip-api.com)): country/region/city, ISP/org, ASN, mobile, proxy/VPN/Tor, hosting/IDC
- **DNSBL blacklists**: `zen.spamhaus.org`, `bl.spamcop.net`, `b.barracudacentral.org`, `dnsbl.sorbs.net`
- **Score** (higher = cleaner): starts at 100, proxy −30, hosting −20, each blacklist hit −15

## Contributing

1. Fork the repository and create a branch (`git checkout -b feature/my-feature`)
2. Commit your changes and open a Pull Request
3. Issues and suggestions are welcome in any language

## License

No license file yet — please open an issue if you have questions about reuse.
