#!/usr/bin/env python3
import requests
import sys

def get(url, params=None):
    try:
        return requests.get(url, params=params, timeout=5)
    except:
        return None


def check_headers(url):
    print("\n[+] Headers:")
    r = get(url)
    if not r:
        print("   - Bağlantı hatası")
        return
    for key in ["Server", "X-Powered-By"]:
        print(f"   - {key}: {r.headers.get(key, 'yok')}")


def check_xss(url):
    print("\n[+] XSS kontrolü:")
    payload = "<script>alert(1)</script>"
    r = get(url, {"q": payload})
    if r and payload in r.text:
        print("   ! Olası XSS bulundu:", r.url)
    else:
        print("   - XSS izi yok")


def check_sqli(url):
    print("\n[+] SQL Injection kontrolü:")
    payload = "' OR 1=1--"
    r = get(url, {"id": payload})
    if r and any(err in r.text.lower() for err in ["sql", "mysql", "syntax"]):
        print("   ! Olası SQLi bulundu:", r.url)
    else:
        print("   - SQLi izi yok")


def main():
    if len(sys.argv) != 2:
        print("Kullanım: python3 scanner.py <url>")
        sys.exit(1)

    target = sys.argv[1]
    print("[*] Hedef:", target)

    check_headers(target)
    check_xss(target)
    check_sqli(target)

    print("\nTamamlandı.\n")


if __name__ == "__main__":
    main()

