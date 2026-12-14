import ipaddress
import platform
import socket
import subprocess
from datetime import datetime

# Kontrol edilecek yaygin TCP portlari
PORTS = [80, 8080, 23, 22, 3389, 53, 443, 445]

PING_TIMEOUT_MS = 1000
MAX_HOSTS = 256


def validate_ip_range(start_ip, end_ip):
    """IP araliginin gecerli ve guvenli oldugunu kontrol eder."""

    try:
        start = ipaddress.ip_address(start_ip)
        end = ipaddress.ip_address(end_ip)

        if start.version != 4 or end.version != 4:
            raise ValueError("Yalnizca IPv4 adresleri desteklenir.")

        if not start.is_private or not end.is_private:
            raise ValueError("Yalnizca ozel/yerel IP adresleri kullanilabilir.")

        if int(start) > int(end):
            raise ValueError("Baslangic IP adresi bitis adresinden buyuk olamaz.")

        host_count = int(end) - int(start) + 1

        if host_count > MAX_HOSTS:
            raise ValueError(
                f"En fazla {MAX_HOSTS} IP adresi taranabilir."
            )

        return start, end

    except ValueError as error:
        print(f"[HATA] {error}")
        return None, None


def ping_host(ip):
    """Bir IP adresinin erisilebilirligini kontrol eder."""

    system = platform.system().lower()

    if system == "windows":
        command = ["ping", "-n", "1", "-w",
                   str(PING_TIMEOUT_MS), str(ip)]
    else:
        command = ["ping", "-c", "1", "-W", "1", str(ip)]

    try:
        result = subprocess.run(
            command,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            timeout=3
        )

        return result.returncode == 0

    except (subprocess.TimeoutExpired, OSError):
        return False


def scan_ports(ip, ports):
    """Belirtilen IP adresindeki TCP portlarini kontrol eder."""

    open_ports = []

    for port in ports:
        try:
            with socket.socket(
                socket.AF_INET,
                socket.SOCK_STREAM
            ) as sock:

                sock.settimeout(1)
                result = sock.connect_ex((str(ip), port))

                if result == 0:
                    open_ports.append(port)

        except OSError:
            continue

    return open_ports


def scan_network(start_ip, end_ip):
    """IP araligini tarar ve sonuclari raporlar."""

    start, end = validate_ip_range(start_ip, end_ip)

    if start is None:
        return

    print("\n" + "=" * 55)
    print("             NETWORK SCANNER")
    print("=" * 55)

    print(f"Baslangic IP : {start}")
    print(f"Bitis IP     : {end}")
    print(f"Kontrol edilen portlar: {PORTS}")
    print("-" * 55)

    reachable_hosts = 0
    total_open_ports = 0

    current_ip = int(start)
    end_ip_number = int(end)

    while current_ip <= end_ip_number:
        ip = ipaddress.ip_address(current_ip)

        print(f"\n[+] Kontrol ediliyor: {ip}")

        if ping_host(ip):
            reachable_hosts += 1
            print(f"[ERISILEBILIR] {ip}")

            open_ports = scan_ports(ip, PORTS)

            if open_ports:
                print(f"[ACIK PORTLAR] {open_ports}")
                total_open_ports += len(open_ports)
            else:
                print("[BILGI] Acik port bulunamadi.")

        else:
            print(f"[ERISILEMIYOR] {ip}")

        current_ip += 1

    print("\n" + "=" * 55)
    print("                TARAMA RAPORU")
    print("=" * 55)
    print(f"Erisilebilir cihaz sayisi : {reachable_hosts}")
    print(f"Bulunan acik port sayisi  : {total_open_ports}")
    print(f"Tarama bitis zamani       : {datetime.now()}")
    print("=" * 55)


def main():
    print("=" * 55)
    print("       PYTHON NETWORK SCANNER")
    print("       Ping Scan + TCP Port Scan")
    print("=" * 55)

    start_ip = input("Baslangic IP adresini girin: ").strip()
    end_ip = input("Bitis IP adresini girin: ").strip()

    scan_network(start_ip, end_ip)


if __name__ == "__main__":
    main()