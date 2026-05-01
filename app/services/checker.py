import requests
import subprocess
import time

def extract_host(url):
    url = url.strip()

    # hilangkan http/https
    if url.startswith("http://"):
        url = url.replace("http://", "")
    elif url.startswith("https://"):
        url = url.replace("https://", "")

    # ambil host saja (tanpa path)
    return url.split("/")[0]


def is_ip(address):
    parts = address.split(".")
    return len(parts) == 4 and all(p.isdigit() for p in parts)


def ping_host(host):
    try:
        result = subprocess.run(
            ["ping", "-c", "1", host],
            stdout=subprocess.DEVNULL
        )
        return result.returncode == 0
    except:
        return False


def check_website(url, retries=3):
    clean = url.strip()
    host = extract_host(clean)

    # 🔥 DETEKSI IP WALAU ADA http
    if is_ip(host):
        print(f"{host} → PING CHECK")
        return ping_host(host)

    # 🔥 HTTP CHECK
    if not clean.startswith("http"):
        clean = "http://" + clean

    for i in range(retries):
        try:
            start = time.time()
            r = requests.get(clean, timeout=5)
            response_time = round(time.time() - start, 2)

            print(f"{clean} → {r.status_code} ({response_time}s)")

            if r.status_code == 200:
                return True

        except Exception as e:
            print("ERROR:", e)

    return False