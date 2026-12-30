# IP Checker

[English](README.md) | 简体中文

一个轻量的命令行工具，用于检测 IPv4 地址的纯净度与信誉：通过 ip-api.com 查询地理位置、ISP/ASN、代理和机房属性，检测常见 DNSBL 黑名单，并给出 0–100 的综合纯净度评分。

**欢迎全球开发者使用和参与本项目！** 无论是新增黑名单源、改进评分逻辑，还是补充文档和翻译，都欢迎提交 Issue 或 Pull Request。

## 环境要求

- Python 3.8+
- 依赖：`dnspython`、`requests`

## 安装

```bash
git clone git@github.com:LT-ZHONG/ip_checker.git
cd ip_checker
python3 -m venv .venv
source .venv/bin/activate
pip install dnspython requests
```

## 使用方法

```bash
# 检测本机当前公网 IP
python main.py

# 检测指定 IPv4 地址
python main.py 1.1.1.1
```

## 检测内容

- **IP 属性**（数据来自 [ip-api.com](http://ip-api.com)）：国家/地区/城市、ISP/组织、ASN、是否移动网络、是否代理/VPN/Tor、是否机房/IDC
- **DNSBL 黑名单**：`zen.spamhaus.org`、`bl.spamcop.net`、`b.barracudacentral.org`、`dnsbl.sorbs.net`
- **评分规则**（分数越高越纯净）：满分 100，代理 −30，机房 −20，每命中一个黑名单 −15

## 参与贡献

1. Fork 本仓库并创建分支（`git checkout -b feature/my-feature`）
2. 提交修改并发起 Pull Request
3. 欢迎用任何语言提交 Issue 或建议

## 许可证

本项目基于 [MIT License](LICENSE) 开源。
