import os
from config import R, G, Y, B, M, C, W, X, seperator

class PortScannerTools:
    """Port tarama araçları koleksiyonu"""
    
    @staticmethod
    def tool_2_quick_nmap():
        """Tool 2: Hızlı Nmap Taraması"""
        seperator("TOOL 2: HIZLI NMAP TARAMASI")
        target = input(f"{W}Hedef: {X}").strip()
        print(f"\n{Y}[*] Hızlı tarama başlıyor...{X}\n")
        cmd = f"nmap -F {target}"
        os.system(cmd)
    
    @staticmethod
    def tool_3_comprehensive_scan():
        """Tool 3: Kapsamlı Nmap Taraması"""
        seperator("TOOL 3: KAPSAMLI NMAP TARAMASI")
        target = input(f"{W}Hedef: {X}").strip()
        print(f"\n{Y}[*] Kapsamlı tarama başlıyor...{X}\n")
        cmd = f"nmap -sV -p- -O {target}"
        os.system(cmd)
    
    @staticmethod
    def tool_4_version_detection():
        """Tool 4: Servis Versiyon Tespiti"""
        seperator("TOOL 4: SERVİS VERSIYON TESPİTİ")
        target = input(f"{W}Hedef: {X}").strip()
        port = input(f"{W}Port (veya 'all'): {X}").strip()
        print(f"\n{Y}[*] Versiyon tespiti başlıyor...{X}\n")
        if port == 'all':
            cmd = f"nmap -sV -p- {target}"
        else:
            cmd = f"nmap -sV -p {port} {target}"
        os.system(cmd)
    
    @staticmethod
    def tool_5_os_detection():
        """Tool 5: İşletim Sistemi Tespiti"""
        seperator("TOOL 5: İŞLETİM SİSTEMİ TESPİTİ")
        target = input(f"{W}Hedef: {X}").strip()
        print(f"\n{Y}[*] OS tespiti başlıyor...{X}\n")
        cmd = f"nmap -O {target}"
        os.system(cmd)
    
    @staticmethod
    def tool_6_udp_scan():
        """Tool 6: UDP Taraması"""
        seperator("TOOL 6: UDP TARAMASI")
        target = input(f"{W}Hedef: {X}").strip()
        print(f"\n{Y}[*] UDP taraması başlıyor (yavaş olabilir)...{X}\n")
        cmd = f"nmap -sU {target}"
        os.system(cmd)
    
    @staticmethod
    def tool_7_stealth_scan():
        """Tool 7: Gizli Tarama (SYN)"""
        seperator("TOOL 7: GİZLİ TARAMA (SYN)")
        target = input(f"{W}Hedef: {X}").strip()
        print(f"\n{Y}[*] SYN stealth taraması başlıyor...{X}\n")
        cmd = f"nmap -sS {target}"
        os.system(cmd)
    
    @staticmethod
    def tool_8_aggressive_scan():
        """Tool 8: Agresif Tarama"""
        seperator("TOOL 8: AGRESİF TARAMA")
        target = input(f"{W}Hedef: {X}").strip()
        print(f"\n{Y}[*] Agresif tarama başlıyor...{X}\n")
        cmd = f"nmap -A -T4 {target}"
        os.system(cmd)
    
    @staticmethod
    def tool_9_traceroute():
        """Tool 9: Traceroute Analizi"""
        seperator("TOOL 9: TRACEROUTE ANALİZİ")
        target = input(f"{W}Hedef: {X}").strip()
        print(f"\n{Y}[*] Traceroute analizi başlıyor...{X}\n")
        cmd = f"nmap --traceroute {target}"
        os.system(cmd)
    
    @staticmethod
    def tool_10_firewall_detection():
        """Tool 10: Güvenlik Duvarı Tespiti"""
        seperator("TOOL 10: GÜVENLİK DUVARI TESPİTİ")
        target = input(f"{W}Hedef: {X}").strip()
        print(f"\n{Y}[*] Firewall tespiti başlıyor...{X}\n")
        cmd = f"nmap -sA -p 1-1000 {target}"
        os.system(cmd)
