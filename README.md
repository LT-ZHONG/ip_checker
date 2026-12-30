# IP Checker

[English](#english) | [简体中文](#简体中文)

---

## English

A lightweight command-line tool for checking an IPv4 address's reputation and purity: it looks up geolocation, ISP/ASN, proxy and hosting attributes via ip-api.com, checks common DNSBL blacklists, and outputs a 0–100 cleanliness score.

**Welcome, developers from all over the world!** Contributions, issues, and ideas are warmly welcome — whether it's a new blacklist source, better scoring, or a translation.

### Requirements

- Python 3.8+
- Dependencies: `dnspython`, `requests`

### Installation

```bash
git clone git@github.com:LT-ZHONG/ip_checker.git
cd ip_checker
python3 -m venv .venv
source .venv/bin/activate
pip install dnspython requests
```

### Usage

```bash
# Check the current public IP
python main.py

# Check a specific IPv4 address
python main.py 1.1.1.1
```

### What it checks

- **IP attributes** (via [ip-api.com](http://ip-api.com)): country/region/city, ISP/org, ASN, mobile, proxy/VPN/Tor, hosting/IDC
- **DNSBL blacklists**: `zen.spamhaus.org`, `bl.spamcop.net`, `b.barracudacentral.org`, `dnsbl.sorbs.net`
- **Score** (higher = cleaner): starts at 100, proxy −30, hosting −20, each blacklist hit −15

### Contributing

1. Fork the repository and create a branch (`git checkout -b feature/my-feature`)
2. Commit your changes and open a Pull Request
3. Issues and suggestions are welcome in any language

### License

No license file yet — please open an issue if you have questions about reuse.

---

## 简体中文

一个轻量的命令行工具，用于检测 IPv4 地址的纯净度与信誉：通过 ip-api.com 查询地理位置、ISP/ASN、代理和机房属性，检测常见 DNSBL 黑名单，并给出 0–100 的综合纯净度评分。

**欢迎全球开发者使用和参与本项目！** 无论是新增黑名单源、改进评分逻辑，还是补充文档和翻译，都欢迎提交 Issue 或 Pull Request。

### 环境要求

- Python 3.8+
- 依赖：`dnspython`、`requests`

### 安装

```bash
git clone git@github.com:LT-ZHONG/ip_checker.git
cd ip_checker
python3 -m venv .venv
source .venv/bin/activate
pip install dnspython requests
```

### 使用方法

```bash
# 检测本机当前公网 IP
python main.py

# 检测指定 IPv4 地址
python main.py 1.1.1.1
```

### 检测内容

- **IP 属性**（数据来自 [ip-api.com](http://ip-api.com)）：国家/地区/城市、ISP/组织、ASN、是否移动网络、是否代理/VPN/Tor、是否机房/IDC
- **DNSBL 黑名单**：`zen.spamhaus.org`、`bl.spamcop.net`、`b.barracudacentral.org`、`dnsbl.sorbs.net`
- **评分规则**（分数越高越纯净）：满分 100，代理 −30，机房 −20，每命中一个黑名单 −15

### 参与贡献

1. Fork 本仓库并创建分支（`git checkout -b feature/my-feature`）
2. 提交修改并发起 Pull Request
3. 欢迎用任何语言提交 Issue 或建议

### 许可证

仓库暂未添加许可证文件，如有复用相关问题请提交 Issue。
