import random
import time
from datetime import datetime, timedelta

# Konfigurasi
OUTPUT_FILE = "vinix_access.log"
NUM_LOGS = 1000 # Jumlah baris log yang ingin dibuat

# Data Dummy untuk Simulasi
IPS = [
    "192.168.1.10", "10.0.0.5", "172.16.0.23", # Local/Internal
    "203.0.113.45", "198.51.100.12", "45.33.22.11", # Public IPs
    "185.220.101.5", "103.20.15.1" # Attacker IPs
]

USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/14.1.1 Safari/605.1.15",
    "Mozilla/5.0 (Linux; Android 10; SM-A205U) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.120 Mobile Safari/537.36",
    "sqlmap/1.5.2#stable", # Tools Hacking
    "Nmap Scripting Engine", # Scanner
    "Nikto/2.1.6" # Scanner
]

URLS_NORMAL = [
    "/", "/about-us", "/services", "/contact", "/blog/cybersecurity-trends", 
    "/products/detail?id=50", "/assets/css/style.css", "/assets/js/main.js", "/login"
]

ATTACKS = [
    # SQL Injection
    "/products?id=1' OR '1'='1",
    "/login.php?user=admin'--",
    "/api/users?id=10 UNION SELECT null, username, password FROM users--",
    
    # XSS (Cross Site Scripting)
    "/search?q=<script>alert('hacked')</script>",
    "/comment?msg=<img src=x onerror=alert(1)>",
    
    # Path Traversal
    "/download?file=../../../../etc/passwd",
    "/view?page=../boot.ini",
    
    # Brute Force / Scanning
    "/admin/config.php",
    "/wp-login.php",
    "/.env",
    "/phpinfo.php"
]

def generate_log_line():
    # Pilih IP secara acak
    ip = random.choice(IPS)
    
    # Tentukan apakah ini log Normal atau Serangan (30% kemungkinan serangan)
    is_attack = random.random() < 0.3
    
    if is_attack:
        path = random.choice(ATTACKS)
        status = random.choice([200, 403, 404, 500])
        # Jika serangan, kadang gunakan User Agent hacker
        ua = random.choice(USER_AGENTS) if random.random() > 0.5 else random.choice(USER_AGENTS[3:])
    else:
        path = random.choice(URLS_NORMAL)
        status = random.choice([200, 200, 200, 301, 304]) # Lebih sering sukses
        ua = random.choice(USER_AGENTS[:3]) # User agent normal

    # Timestamp sekarang (agar Live)
    now = datetime.now()
    # Sedikit variasi waktu mundur agar tidak semua detik sama
    delta = timedelta(seconds=random.randint(0, 3600)) 
    log_time = (now - delta).strftime("%d/%b/%Y:%H:%M:%S +0700")

    size = random.randint(500, 5000)
    referrer = "https://vinix7.id/"
    method = random.choice(["GET", "POST"])

    # Format Log Nginx/Apache Combined
    # IP - - [Date] "METHOD URL PROTOCOL" Status Size "Referrer" "UserAgent"
    log_line = f'{ip} - - [{log_time}] "{method} {path} HTTP/1.1" {status} {size} "{referrer}" "{ua}"'
    
    return log_line

# Eksekusi
print(f"Generating {NUM_LOGS} dummy logs for vinix7.id...")
with open(OUTPUT_FILE, "w") as f:
    for _ in range(NUM_LOGS):
        f.write(generate_log_line() + "\n")

print(f"Selesai! File '{OUTPUT_FILE}' siap digunakan di Logstash.")