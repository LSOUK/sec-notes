# -*- coding: utf-8 -*-
"""多线程端口扫描器 —— W4 工具 1"""
import socket
import sys
from concurrent.futures import ThreadPoolExecutor

def scan(host, port, timeout=1.0):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(timeout)
    try:
        s.connect((host, port))
        return port
    except Exception:
        return None
    finally:
        s.close()

def main():
    if len(sys.argv) < 2:
        print("用法: python 端口扫描器.py <目标IP> [起始端口] [结束端口]")
        sys.exit(1)
    host = sys.argv[1]
    start = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    end = int(sys.argv[3]) if len(sys.argv) > 3 else 1024

    print(f"[*] 扫描 {host} 端口 {start}-{end}")
    with ThreadPoolExecutor(max_workers=100) as ex:
        results = [p for p in ex.map(lambda p: scan(host, p), range(start, end + 1)) if p]

    for p in results:
        print(f"[+] {p} open")
    print(f"[*] 完成，共 {len(results)} 个开放端口")

if __name__ == "__main__":
    main()
