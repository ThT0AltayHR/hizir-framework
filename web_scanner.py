import os
import requests
from config import R, G, Y, B, M, C, W, X, seperator

class WebScannerTools:
    @staticmethod
    def tool_11_nikto():
        seperator("TOOL 11: NIKTO WEB TARAMASI")
        target = input(f"{W}URL (http://example.com): {X}").strip()
        print(f"\n{Y}[*] Nikto taraması başlıyor...{X}\n")
        cmd = f"nikto -h {target}"
        os.system(cmd)
    
    @staticmethod
    def tool_12_dirb_enumeration():
        seperator("TOOL 12: DIRB DİZİN KEŞFİ")
        target = input(f"{W}URL (http://example.com): {X}").strip()
        wordlist = input(f"{W}Wordlist yolu: {X}").strip()
        if not wordlist:
            wordlist = "/usr/share/dirb/wordlists/common.txt"
        print(f"\n{Y}[*] Dirb taraması başlıyor...{X}\n")
        cmd = f"dirb {target} {wordlist}"
        os.system(cmd)
    
    @staticmethod
    def tool_13_wfuzz():
        seperator("TOOL 13: WFUZZ FUZZING")
        target = input(f"{W}URL (http://example.com/FUZZ): {X}").strip()
        wordlist = input(f"{W}Wordlist yolu: {X}").strip()
        print(f"\n{Y}[*] Wfuzz başlıyor...{X}\n")
        cmd = f"wfuzz -w {wordlist} {target}"
        os.system(cmd)
    
    @staticmethod
    def tool_14_sqlmap():
        seperator("TOOL 14: SQLMAP SQL İNJECTION")
        url = input(f"{W}Hedef URL: {X}").strip()
        print(f"\n{Y}[*] SQLMap taraması başlıyor...{X}\n")
        cmd = f"sqlmap -u {url} --batch"
        os.system(cmd)
    
    @staticmethod
    def tool_15_xssstrike():
        seperator("TOOL 15: XSSSTRIKE XSS TARAMASI")
        url = input(f"{W}Hedef URL: {X}").strip()
        print(f"\n{Y}[*] XSSStrike başlıyor...{X}\n")
        cmd = f"python3 xssstrike.py -u {url}"
        os.system(cmd)
    
    @staticmethod
    def tool_16_burp_simulation():
        seperator("TOOL 16: BURP SUITE SİMULASYONU")
        url = input(f"{W}Hedef URL: {X}").strip()
        print(f"\n{Y}[*] Burp benzeri tarama başlıyor...{X}\n")
        print(f"{C}$ burpsuite --project={url}.burp{X}\n")
    
    @staticmethod
    def tool_17_cors_checker():
        seperator("TOOL 17: CORS KONTROL ARACI")
        url = input(f"{W}Hedef URL: {X}").strip()
        print(f"\n{Y}[*] CORS kontrol başlıyor...{X}\n")
        try:
            response = requests.options(url, headers={'Origin': 'http://attacker.com'}, timeout=5)
            cors_headers = response.headers
            print(f"{M}CORS Headers:{X}")
            for key, value in cors_headers.items():
                if 'access-control' in key.lower():
                    print(f"  {C}{key}: {value}{X}")
        except Exception as e:
            print(f"{R}[!] Hata: {e}{X}")
    
    @staticmethod
    def tool_18_jwt_analyzer():
        seperator("TOOL 18: JWT TOKEN ANALİZİ")
        token = input(f"{W}JWT Token: {X}").strip()
        print(f"\n{Y}[*] JWT analiz başlıyor...{X}\n")
        try:
            import base64
            parts = token.split('.')
            if len(parts) != 3:
                print(f"{R}[!] Geçersiz JWT formatı{X}")
                return
            header = base64.urlsafe_b64decode(parts[0] + '==')
            payload = base64.urlsafe_b64decode(parts[1] + '==')
            print(f"{G}Header:{X}\n{header.decode()}\n")
            print(f"{G}Payload:{X}\n{payload.decode()}\n")
        except Exception as e:
            print(f"{R}[!] Hata: {e}{X}")
    
    @staticmethod
    def tool_19_api_tester():
        seperator("TOOL 19: API GÜVENLİK TESTİ")
        url = input(f"{W}API Endpoint: {X}").strip()
        method = input(f"{W}Metod (GET/POST): {X}").strip().upper()
        print(f"\n{Y}[*] API test başlıyor...{X}\n")
        try:
            if method == "GET":
                response = requests.get(url, timeout=5)
            else:
                response = requests.post(url, timeout=5)
            print(f"{G}Status Code: {response.status_code}{X}")
        except Exception as e:
            print(f"{R}[!] Hata: {e}{X}")
    
    @staticmethod
    def tool_20_certificate_checker():
        seperator("TOOL 20: SSL/TLS SERTİFİKA KONTROLÜ")
        domain = input(f"{W}Domain: {X}").strip()
        print(f"\n{Y}[*] Sertifika kontrol başlıyor...{X}\n")
        cmd = f"nmap -p 443 --script ssl-cert {domain}"
        os.system(cmd)
