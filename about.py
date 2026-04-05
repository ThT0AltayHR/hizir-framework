from config import R, G, Y, B, M, C, W, X, pro_banner, seperator

def show_about():
    pro_banner()
    seperator("HIZIR v3.0 - HAKKINDA")
    print(f"""
{G}[*] PROJE HAKKINDA:{X}
    HIZIR, 80+ araçtan olusan Penetration Testing Framework'udu.
    Profesyonel siber guvenlik uzmanları icin tasarlandi.

{G}[*] OZELLIKLER:{X}
    + 80+ Guvenlik Tarama Araci
    + Nmap Dosya Analizi
    + Otomatik Zafiyet Tespiti
    + CVE Veritabani
    + Brute Force Aracları

{G}[*] KURULUM:{X}
    pip install -r requirements.txt
    python3 main.py
    """)
    input(f"{W}ENTER ile devam...{X}")

def show_contact():
    pro_banner()
    seperator("ILETISIM")
    print(f"""
{G}[*] GELISTIRICI:{X}
    Ad: THT0AltayHR (AltayHR)
    Alanı: Penetration Testing

{G}[*] ILETISIM:{X}
    Telegram: https://t.me/AltayHR
    Turk Hack Team: https://www.turkhackteam.org/uye/altayhr.1035004/

{G}[*] DESTEK:{X}
    Sorulariniz: @AltayHR
    """)
    input(f"{W}ENTER ile devam...{X}")

def show_license():
    pro_banner()
    seperator("LISANS")
    print(f"""
{R}[!!!] YASAL UYARI [!!!]{X}

Bu yazilim sadece YETKILİ penetration testing icin kullanilmalidir.

{G}[*] YASAK:{X}
    - Izin olmadan erisim
    - Veri hirsizligi
    - Illegal faaliyetler

{G}[*] IZIN VERILEN:{X}
    - Kendi sistemlerinizin testi
    - Yasal penetration testing
    - Egitim amaçlı kullanim

{G}[*] LISANS:{X}
    GNU GENERAL PUBLIC LICENSE v3.0
    """)
    input(f"{W}ENTER ile devam...{X}")

def show_features():
    pro_banner()
    seperator("OZELLIKLER")
    print(f"""
{G}[*] 80+ ARAÇ:{X}

MODUL 1-10: PORT TARAMA
    [2-10] Nmap Taraması, Version Detection, OS Detection

MODUL 11-20: WEB SCANNER
    [11-20] Nikto, Dirb, SQLMap, XSSStrike

MODUL 21-30: KRIPTO & NETWORK
    [21-30] Hash, Password, Base64, DNS Lookup

MODUL 31-40: BRUTE FORCE
    [31-40] SSH, FTP, HTTP, RDP, MySQL

MODUL 41-50: VULNERABILITY
    [41-50] Metasploit, Searchsploit, CVE Checker

MODUL 51-80: ADVANCED
    [51-80] Reverse Shell, Binary Analysis, Forensics
    """)
    input(f"{W}ENTER ile devam...{X}")
