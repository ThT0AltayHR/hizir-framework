import os
import socket
import hashlib
from config import R, G, Y, B, M, C, W, X, seperator

class CryptoNetworkTools:
    
    @staticmethod
    def tool_21_hash_analyzer():
        seperator("TOOL 21: HASH ANALIZI VE CRACK")
        hash_value = input(f"{W}Hash Degeri: {X}").strip()
        hash_len = len(hash_value)
        hash_types = {32: "MD5", 40: "SHA1", 64: "SHA256", 128: "SHA512"}
        hash_type = hash_types.get(hash_len, "BILINMEYEN")
        print(f"\n{G}Hash Tipi: {hash_type}{X}")
        print(f"{C}Hash: {hash_value}{X}\n")
    
    @staticmethod
    def tool_22_password_strength():
        seperator("TOOL 22: SIFRE GUCU ANALIZI")
        password = input(f"{W}Sifre: {X}").strip()
        score = 0
        if len(password) >= 8:
            score += 20
        if any(c.isupper() for c in password):
            score += 20
        if any(c.islower() for c in password):
            score += 20
        if any(c.isdigit() for c in password):
            score += 20
        if any(c in "!@#$%^&*()" for c in password):
            score += 20
        print(f"\n{G}Guc Skoru: {score}/100{X}")
    
    @staticmethod
    def tool_23_base64_encoder():
        seperator("TOOL 23: BASE64 KODLAYICI/COZUCU")
        import base64
        choice = input(f"{W}(E)ncode veya (D)ecode: {X}").strip().upper()
        text = input(f"{W}Metin: {X}").strip()
        try:
            if choice == 'E':
                result = base64.b64encode(text.encode()).decode()
                print(f"\n{G}Encoded:{X}\n{C}{result}{X}")
            elif choice == 'D':
                result = base64.b64decode(text).decode()
                print(f"\n{G}Decoded:{X}\n{C}{result}{X}")
        except Exception as e:
            print(f"{R}[!] Hata: {e}{X}")
    
    @staticmethod
    def tool_24_md5_hasher():
        seperator("TOOL 24: MD5 HASH OLUSTURUCU")
        text = input(f"{W}Metni hash et: {X}").strip()
        md5_hash = hashlib.md5(text.encode()).hexdigest()
        print(f"\n{G}MD5 Hash:{X}\n{C}{md5_hash}{X}")
    
    @staticmethod
    def tool_25_sha256_hasher():
        seperator("TOOL 25: SHA256 HASH OLUSTURUCU")
        text = input(f"{W}Metni hash et: {X}").strip()
        sha256_hash = hashlib.sha256(text.encode()).hexdigest()
        print(f"\n{G}SHA256 Hash:{X}\n{C}{sha256_hash}{X}")
    
    @staticmethod
    def tool_26_ip_converter():
        seperator("TOOL 26: IP ADRESI DONUSTURUCU")
        ip = input(f"{W}IP Adresi: {X}").strip()
        try:
            parts = ip.split('.')
            decimal = int(parts[0]) * 256**3 + int(parts[1]) * 256**2 + int(parts[2]) * 256 + int(parts[3])
            print(f"\n{G}IP Adresi: {ip}{X}")
            print(f"{G}Ondalik: {decimal}{X}")
        except:
            print(f"{R}[!] Gecersiz IP adresi{X}")
    
    @staticmethod
    def tool_27_dns_lookup():
        seperator("TOOL 27: DNS LOOKUP")
        domain = input(f"{W}Domain: {X}").strip()
        try:
            ip = socket.gethostbyname(domain)
            print(f"\n{G}Domain: {domain}{X}")
            print(f"{G}IP Adresi: {ip}{X}")
        except:
            print(f"{R}[!] Domain cozulemedi{X}")
    
    @staticmethod
    def tool_28_whois_lookup():
        seperator("TOOL 28: WHOIS LOOKUP")
        domain = input(f"{W}Domain: {X}").strip()
        print(f"\n{Y}[*] WHOIS sorgusu yapiliyor...{X}\n")
        cmd = f"whois {domain}"
        os.system(cmd)
    
    @staticmethod
    def tool_29_reverse_dns():
        seperator("TOOL 29: TERS DNS ARAMA")
        ip = input(f"{W}IP Adresi: {X}").strip()
        try:
            domain = socket.gethostbyaddr(ip)
            print(f"\n{G}IP: {ip}{X}")
            print(f"{G}Domain: {domain[0]}{X}")
        except:
            print(f"{R}[!] Ters DNS cozumu basarisiz{X}")
    
    @staticmethod
    def tool_30_subnet_calculator():
        seperator("TOOL 30: SUBNET HESAPLAMA")
        ip = input(f"{W}IP/CIDR (192.168.1.0/24): {X}").strip()
        try:
            import ipaddress
            network = ipaddress.ip_network(ip, strict=False)
            print(f"\n{G}Network: {network}{X}")
            print(f"{G}Subnet Mask: {network.netmask}{X}")
            print(f"{G}Broadcast: {network.broadcast_address}{X}")
        except:
            print(f"{R}[!] Gecersiz CIDR formati{X}")
