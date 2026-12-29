import ipaddress
import socket
import sys
import dns.resolver
import requests

# 常用的 DNSBL (DNS黑名单) 服务器列表
DNSBLS = [
    "zen.spamhaus.org",
    "bl.spamcop.net",
    "b.barracudacentral.org",
    "dnsbl.sorbs.net",
]


def get_public_ip():
  """获取本机当前的公网 IP"""
  try:
    resp = requests.get("https://api.ipify.org?format=json", timeout=5)
    return resp.json().get("ip")
  except Exception as e:
    print(f"[!] 获取本机公网 IP 失败: {e}")
    return None


def validate_ip(ip_str):
  """验证是否为合法的 IPv4 地址（DNSBL 主要支持 IPv4）"""
  try:
    ip = ipaddress.ip_address(ip_str)
    return isinstance(ip, ipaddress.IPv4Address)
  except ValueError:
    return False


def check_ip_api(ip):
  """调用免费的 ip-api.com 检测基础信息、代理、机房属性"""
  url = f"http://ip-api.com/json/{ip}?fields=status,message,country,regionName,city,isp,org,as,mobile,proxy,hosting,query"
  try:
    resp = requests.get(url, timeout=10)
    data = resp.json()
    if data.get("status") == "success":
      return data
    else:
      return {"error": data.get("message", "Unknown error")}
  except Exception as e:
    return {"error": str(e)}


def check_dnsbl(ip):
  """使用 dnspython 检查 IP 是否在常见黑名单中"""
  reversed_ip = ".".join(reversed(ip.split(".")))
  results = {}
  resolver = dns.resolver.Resolver()
  resolver.timeout = 2
  resolver.lifetime = 2

  for bl in DNSBLS:
    query = f"{reversed_ip}.{bl}"
    try:
      answers = resolver.resolve(query, "A")
      # 如果有返回结果（通常是 127.0.0.x），说明在黑名单中
      results[bl] = [str(rdata) for rdata in answers]
    except dns.resolver.NXDOMAIN:
      # 域名不存在，说明不在该黑名单中（纯净）
      results[bl] = None
    except dns.resolver.Timeout:
      results[bl] = "TIMEOUT"
    except Exception:
      results[bl] = "ERROR"
  return results


def calculate_score(api_data, dnsbl_results):
  """综合评分机制 (满分 100，分数越高越纯净)"""
  score = 100
  reasons = []

  if "error" not in api_data:
    if api_data.get("proxy"):
      score -= 30
      reasons.append("被标记为代理/VPN/Tor 节点 (-30)")
    if api_data.get("hosting"):
      score -= 20
      reasons.append("属于数据中心/机房 IP，非住宅宽带 (-20)")
    if api_data.get("mobile"):
      reasons.append("属于移动蜂窝网络 IP (+0, 通常纯净度高)")

  bl_hits = 0
  for bl, status in dnsbl_results.items():
    if isinstance(status, list):
      bl_hits += 1
      score -= 15
      reasons.append(f"命中黑名单 {bl} ({status}) (-15)")

  score = max(0, score)
  return score, reasons


def main():
  if len(sys.argv) > 1:
    target_ip = sys.argv[1]
  else:
    print("[*] 未指定 IP，正在获取本机公网 IP...")
    target_ip = get_public_ip()
    if not target_ip:
      sys.exit(1)

  if not validate_ip(target_ip):
    print(f"[!] 无效的 IPv4 地址: {target_ip}")
    sys.exit(1)

  print(f"\n{'='*50}")
  print(f" 正在检测 IP: {target_ip}")
  print(f"{'='*50}")

  # 1. 基础属性与风控检测
  print("[1/2] 正在查询 IP 属性 (ISP / 代理 / 机房)...")
  api_data = check_ip_api(target_ip)
  if "error" in api_data:
    print(f"  [-] 查询失败: {api_data['error']}")
  else:
    print(
        f"  - 地理位置: {api_data.get('country')} {api_data.get('regionName')}"
        f" {api_data.get('city')}"
    )
    print(f"  - ISP / 组织: {api_data.get('isp')} / {api_data.get('org')}")
    print(f"  - ASN: {api_data.get('as')}")
    print(f"  - 是否为移动网络 (Mobile): {api_data.get('mobile')}")
    print(f"  - 是否为代理/VPN (Proxy): {api_data.get('proxy')}")
    print(f"  - 是否为机房/IDC (Hosting): {api_data.get('hosting')}")

  # 2. 黑名单检测
  print("\n[2/2] 正在进行 DNSBL 黑名单检测...")
  dnsbl_results = check_dnsbl(target_ip)
  for bl, status in dnsbl_results.items():
    if status is None:
      print(f"  - {bl:<25}: [纯净]")
    elif isinstance(status, list):
      print(f"  - {bl:<25}: [命中黑名单] 返回码: {status}")
    else:
      print(f"  - {bl:<25}: [查询超时/失败]")

  # 3. 综合评估
  score, reasons = calculate_score(api_data, dnsbl_results)
  print(f"\n{'='*50}")
  print(f" 综合纯净度评分: {score} / 100")
  if score >= 80:
    print(" 评级: 优秀 (极高纯净度，适合各类业务)")
  elif score >= 60:
    print(" 评级: 良好 (可能为普通机房 IP 或轻度风险)")
  else:
    print(" 评级: 较差 (存在代理特征或命中黑名单，易触发风控)")

  if reasons:
    print("\n 扣分/提示项:")
    for r in reasons:
      print(f"  * {r}")
  print(f"{'='*50}\n")


if __name__ == "__main__":
  main()
