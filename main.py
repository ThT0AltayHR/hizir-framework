import os
import sys
import time
from config import R, G, Y, B, M, C, W, X, pro_banner, seperator, animasyon, clear

# Import tüm modüller
from nmap_analyzer import NmapFileAnalyzer
from nmap_file_module import module_nmap_file_analyzer
from port_scanner import PortScannerTools
from web_scanner import WebScannerTools
from crypto_network import CryptoNetworkTools
from bruteforce import BruteForceTools
from vulnerability import VulnerabilityTools
from advanced_tools import AdvancedSecurityTools
from about import show_about, show_contact, show_license, show_features

# =====================================================================
# 🎯 MENÜ FONKSIYONLARI
# =====================================================================

def show_port_scanner_menu():
    """Port tarama araçları menüsü"""
    while True:
        pro_banner()
        seperator("PORT TARAMA ARAÇLARI (Tools 2-10)")
        
        print(f"{Y}[2]  {W}Hızlı Nmap Taraması (-F)")
        print(f"{Y}[3]  {W}Kapsamlı Nmap Taraması (-sV -p- -O)")
        print(f"{Y}[4]  {W}Servis Versiyon Tespiti")
        print(f"{Y}[5]  {W}İşletim Sistemi Tespiti (-O)")
        print(f"{Y}[6]  {W}UDP Taraması (-sU)")
        print(f"{Y}[7]  {W}Gizli Tarama - SYN Stealth (-sS)")
        print(f"{Y}[8]  {W}Agresif Tarama (-A -T4)")
        print(f"{Y}[9]  {W}Traceroute Analizi")
        print(f"{Y}[10] {W}Güvenlik Duvarı Tespiti (-sA)")
        print(f"{B}[0]  {W}Geri Dön\n")
        
        choice = input(f"{R}THT{W}@{R}YERALTI{W}:~# {X}").strip()
        
        if choice == '2':
            PortScannerTools.tool_2_quick_nmap()
        elif choice == '3':
            PortScannerTools.tool_3_comprehensive_scan()
        elif choice == '4':
            PortScannerTools.tool_4_version_detection()
        elif choice == '5':
            PortScannerTools.tool_5_os_detection()
        elif choice == '6':
            PortScannerTools.tool_6_udp_scan()
        elif choice == '7':
            PortScannerTools.tool_7_stealth_scan()
        elif choice == '8':
            PortScannerTools.tool_8_aggressive_scan()
        elif choice == '9':
            PortScannerTools.tool_9_traceroute()
        elif choice == '10':
            PortScannerTools.tool_10_firewall_detection()
        elif choice == '0':
            break
        
        time.sleep(1)

def show_web_scanner_menu():
    """Web tarama araçları menüsü"""
    while True:
        pro_banner()
        seperator("WEB SCANNER ARAÇLARI (Tools 11-20)")
        
        print(f"{Y}[11] {W}Nikto Web Taraması")
        print(f"{Y}[12] {W}Dirb Dizin Keşfi")
        print(f"{Y}[13] {W}Wfuzz Fuzzing")
        print(f"{Y}[14] {W}SQLMap SQL İnjection Taraması")
        print(f"{Y}[15] {W}XSSStrike XSS Taraması")
        print(f"{Y}[16] {W}Burp Suite Similasyonu")
        print(f"{Y}[17] {W}CORS Güvenliği Kontrolü")
        print(f"{Y}[18] {W}JWT Token Analizi")
        print(f"{Y}[19] {W}API Güvenlik Testi")
        print(f"{Y}[20] {W}SSL/TLS Sertifika Kontrolü")
        print(f"{B}[0]  {W}Geri Dön\n")
        
        choice = input(f"{R}THT{W}@{R}YERALTI{W}:~# {X}").strip()
        
        if choice == '11':
            WebScannerTools.tool_11_nikto()
        elif choice == '12':
            WebScannerTools.tool_12_dirb_enumeration()
        elif choice == '13':
            WebScannerTools.tool_13_wfuzz()
        elif choice == '14':
            WebScannerTools.tool_14_sqlmap()
        elif choice == '15':
            WebScannerTools.tool_15_xssstrike()
        elif choice == '16':
            WebScannerTools.tool_16_burp_simulation()
        elif choice == '17':
            WebScannerTools.tool_17_cors_checker()
        elif choice == '18':
            WebScannerTools.tool_18_jwt_analyzer()
        elif choice == '19':
            WebScannerTools.tool_19_api_tester()
        elif choice == '20':
            WebScannerTools.tool_20_certificate_checker()
        elif choice == '0':
            break
        
        time.sleep(1)

def show_crypto_network_menu():
    """Crypto ve network araçları menüsü"""
    while True:
        pro_banner()
        seperator("KRİPTO & NETWORK ARAÇLARI (Tools 21-30)")
        
        print(f"{Y}[21] {W}Hash Analizi ve Crack")
        print(f"{Y}[22] {W}Şifre Gücü Analizi")
        print(f"{Y}[23] {W}Base64 Kodlayıcı/Çözücü")
        print(f"{Y}[24] {W}MD5 Hash Oluşturucu")
        print(f"{Y}[25] {W}SHA256 Hash Oluşturucu")
        print(f"{Y}[26] {W}IP Adresi Dönüştürücü")
        print(f"{Y}[27] {W}DNS Lookup")
        print(f"{Y}[28] {W}WHOIS Lookup")
        print(f"{Y}[29] {W}Ters DNS Arama")
        print(f"{Y}[30] {W}Subnet Hesaplama")
        print(f"{B}[0]  {W}Geri Dön\n")
        
        choice = input(f"{R}THT{W}@{R}YERALTI{W}:~# {X}").strip()
        
        if choice == '21':
            CryptoNetworkTools.tool_21_hash_analyzer()
        elif choice == '22':
            CryptoNetworkTools.tool_22_password_strength()
        elif choice == '23':
            CryptoNetworkTools.tool_23_base64_encoder()
        elif choice == '24':
            CryptoNetworkTools.tool_24_md5_hasher()
        elif choice == '25':
            CryptoNetworkTools.tool_25_sha256_hasher()
        elif choice == '26':
            CryptoNetworkTools.tool_26_ip_converter()
        elif choice == '27':
            CryptoNetworkTools.tool_27_dns_lookup()
        elif choice == '28':
            CryptoNetworkTools.tool_28_whois_lookup()
        elif choice == '29':
            CryptoNetworkTools.tool_29_reverse_dns()
        elif choice == '30':
            CryptoNetworkTools.tool_30_subnet_calculator()
        elif choice == '0':
            break
        
        time.sleep(1)

def show_bruteforce_menu():
    """Brute force araçları menüsü"""
    while True:
        pro_banner()
        seperator("BRUTE FORCE ARAÇLARI (Tools 31-40)")
        
        print(f"{Y}[31] {W}SSH Brute Force")
        print(f"{Y}[32] {W}FTP Brute Force")
        print(f"{Y}[33] {W}HTTP Brute Force")
        print(f"{Y}[34] {W}RDP Brute Force")
        print(f"{Y}[35] {W}MySQL Brute Force")
        print(f"{Y}[36] {W}SMTP Brute Force")
        print(f"{Y}[37] {W}POP3 Brute Force")
        print(f"{Y}[38] {W}IMAP Brute Force")
        print(f"{Y}[39] {W}Wordlist Oluşturucu")
        print(f"{Y}[40] {W}John The Ripper Crack")
        print(f"{B}[0]  {W}Geri Dön\n")
        
        choice = input(f"{R}THT{W}@{R}YERALTI{W}:~# {X}").strip()
        
        if choice == '31':
            BruteForceTools.tool_31_ssh_brute()
        elif choice == '32':
            BruteForceTools.tool_32_ftp_brute()
        elif choice == '33':
            BruteForceTools.tool_33_http_brute()
        elif choice == '34':
            BruteForceTools.tool_34_rdp_brute()
        elif choice == '35':
            BruteForceTools.tool_35_mysql_brute()
        elif choice == '36':
            BruteForceTools.tool_36_smtp_brute()
        elif choice == '37':
            BruteForceTools.tool_37_pop3_brute()
        elif choice == '38':
            BruteForceTools.tool_38_imap_brute()
        elif choice == '39':
            BruteForceTools.tool_39_wordlist_generator()
        elif choice == '40':
            BruteForceTools.tool_40_john_cracker()
        elif choice == '0':
            break
        
        time.sleep(1)

def show_vulnerability_menu():
    """Vulnerability araçları menüsü"""
    while True:
        pro_banner()
        seperator("VULNERABILITY ARAÇLARI (Tools 41-50)")
        
        print(f"{Y}[41] {W}Metasploit Framework")
        print(f"{Y}[42] {W}Searchsploit Exploit Arama")
        print(f"{Y}[43] {W}CVE Kontrol Aracı")
        print(f"{Y}[44] {W}Nessus Vulnerability Scanner")
        print(f"{Y}[45] {W}OpenVAS Scanner")
        print(f"{Y}[46] {W}Commix Command İnjection")
        print(f"{Y}[47] {W}BeEF XSS Framework")
        print(f"{Y}[48] {W}Hydra Advanced Menu")
        print(f"{Y}[49] {W}Aircrack-ng WiFi Cracking")
        print(f"{Y}[50] {W}Wireshark Network Sniffer")
        print(f"{B}[0]  {W}Geri Dön\n")
        
        choice = input(f"{R}THT{W}@{R}YERALTI{W}:~# {X}").strip()
        
        if choice == '41':
            VulnerabilityTools.tool_41_metasploit_framework()
        elif choice == '42':
            VulnerabilityTools.tool_42_searchsploit()
        elif choice == '43':
            VulnerabilityTools.tool_43_cve_check()
        elif choice == '44':
            VulnerabilityTools.tool_44_nessus_integration()
        elif choice == '45':
            VulnerabilityTools.tool_45_openvas_scanner()
        elif choice == '46':
            VulnerabilityTools.tool_46_commix_injection()
        elif choice == '47':
            VulnerabilityTools.tool_47_beefxss()
        elif choice == '48':
            VulnerabilityTools.tool_48_hydra_menu()
        elif choice == '49':
            VulnerabilityTools.tool_49_aircrack_wifi()
        elif choice == '50':
            VulnerabilityTools.tool_50_wireshark_sniffer()
        elif choice == '0':
            break
        
        time.sleep(1)

def show_advanced_menu():
    """Advanced security tools menüsü"""
    while True:
        pro_banner()
        seperator("ADVANCED SECURITY TOOLS (Tools 51-80)")
        
        print(f"\n{M}[MODÜL 51-60: NETWORK & FORENSICS]{X}\n")
        print(f"{Y}[51] {W}Reverse Shell Generator")
        print(f"{Y}[52] {W}Payload Encoder")
        print(f"{Y}[53] {W}Binary Analysis")
        print(f"{Y}[54] {W}Memory Forensics")
        print(f"{Y}[55] {W}Log Analysis Tool")
        print(f"{Y}[56] {W}PCAP File Analyzer")
        print(f"{Y}[57] {W}SSL Certificate Generator")
        print(f"{Y}[58] {W}Port Forwarding Tool")
        print(f"{Y}[59] {W}Traffic Analyzer")
        print(f"{Y}[60] {W}Advanced Vulnerability Scanner")
        
        print(f"\n{M}[MODÜL 61-70: SOCIAL ENGINEERING & WEB]{X}\n")
        print(f"{Y}[61] {W}Social Engineering Simulator")
        print(f"{Y}[62] {W}Phishing Template Generator")
        print(f"{Y}[63] {W}Email Header Analyzer")
        print(f"{Y}[64] {W}Domain Reputation Checker")
        print(f"{Y}[65] {W}DNS Enumeration")
        print(f"{Y}[66] {W}Zone Transfer Test")
        print(f"{Y}[67] {W}Subdomain Enumeration")
        print(f"{Y}[68] {W}Website Screenshots")
        print(f"{Y}[69] {W}Robot.txt Analyzer")
        print(f"{Y}[70] {W}Favicon Hash Identifier")
        
        print(f"\n{M}[MODÜL 71-80: EXPLOITATION TOOLS]{X}\n")
        print(f"{Y}[71] {W}Exploit Database Search")
        print(f"{Y}[72] {W}EXIF Data Extractor")
        print(f"{Y}[73] {W}Steganography Tool")
        print(f"{Y}[74] {W}QR Code Generator/Scanner")
        print(f"{Y}[75] {W}GPG Encryption/Decryption")
        print(f"{Y}[76] {W}Credential Dumper Simulator")
        print(f"{Y}[77] {W}Permission Analyzer")
        print(f"{Y}[78] {W}Service Enumeration")
        print(f"{Y}[79] {W}Banner Grabbing")
        print(f"{Y}[80] {W}Protocol Fuzzer")
        print(f"{B}[0]  {W}Geri Dön\n")
        
        choice = input(f"{R}THT{W}@{R}YERALTI{W}:~# {X}").strip()
        
        # Tools 51-60
        if choice == '51':
            AdvancedSecurityTools.tool_51_reverse_shell_generator()
        elif choice == '52':
            AdvancedSecurityTools.tool_52_payload_encoder()
        elif choice == '53':
            AdvancedSecurityTools.tool_53_binary_analysis()
        elif choice == '54':
            AdvancedSecurityTools.tool_54_memory_forensics()
        elif choice == '55':
            AdvancedSecurityTools.tool_55_log_analysis()
        elif choice == '56':
            AdvancedSecurityTools.tool_56_pcap_analyzer()
        elif choice == '57':
            AdvancedSecurityTools.tool_57_ssl_certificate_generator()
        elif choice == '58':
            AdvancedSecurityTools.tool_58_port_forwarding()
        elif choice == '59':
            AdvancedSecurityTools.tool_59_traffic_analyzer()
        elif choice == '60':
            AdvancedSecurityTools.tool_60_vulnerability_scanner_advanced()
        
        # Tools 61-70
        elif choice == '61':
            AdvancedSecurityTools.tool_61_social_engineering_simulator()
        elif choice == '62':
            AdvancedSecurityTools.tool_62_phishing_template_generator()
        elif choice == '63':
            AdvancedSecurityTools.tool_63_email_header_analyzer()
        elif choice == '64':
            AdvancedSecurityTools.tool_64_domain_reputation_checker()
        elif choice == '65':
            AdvancedSecurityTools.tool_65_dns_enumeration()
        elif choice == '66':
            AdvancedSecurityTools.tool_66_zone_transfer_test()
        elif choice == '67':
            AdvancedSecurityTools.tool_67_subdomain_enumeration()
        elif choice == '68':
            AdvancedSecurityTools.tool_68_website_screenshots()
        elif choice == '69':
            AdvancedSecurityTools.tool_69_robots_txt_analyzer()
        elif choice == '70':
            AdvancedSecurityTools.tool_70_favicon_hash_identifier()
        
        # Tools 71-80
        elif choice == '71':
            AdvancedSecurityTools.tool_71_exploit_database_search()
        elif choice == '72':
            AdvancedSecurityTools.tool_72_exif_data_extractor()
        elif choice == '73':
            AdvancedSecurityTools.tool_73_steganography()
        elif choice == '74':
            AdvancedSecurityTools.tool_74_qr_code_tool()
        elif choice == '75':
            AdvancedSecurityTools.tool_75_gpg_encryption()
        elif choice == '76':
            AdvancedSecurityTools.tool_76_credential_dumper()
        elif choice == '77':
            AdvancedSecurityTools.tool_77_permission_analyzer()
        elif choice == '78':
            AdvancedSecurityTools.tool_78_service_enumeration()
        elif choice == '79':
            AdvancedSecurityTools.tool_79_banner_grabbing()
        elif choice == '80':
            AdvancedSecurityTools.tool_80_protocol_fuzzer()
        elif choice == '0':
            break
        
        time.sleep(1)

# =====================================================================
# 🎨 ANA MENÜ
# =====================================================================

def show_main_menu():
    """Ana menü"""
    while True:
        pro_banner()
        
        print(f"{G}╔════════════════════════════════════════════════════════════════════╗{X}")
        print(f"{G}║{W}                  HIZIR v3.0 - MAIN MENU{M}                            ║{X}")
        print(f"{G}║{W}         80+ PROFESSIONAL PENETRATION TESTING FRAMEWORK{M}             ║{X}")
        print(f"{G}╚════════════════════════════════════════════════════════════════════╝{X}\n")
        
        print(f"{M}[NMAP ANALİZ VE RECONNAISSANCE]{X}\n")
        print(f"{Y}[A] {W}NMAP DOSYA ANALİZİ{X} - Mevcut nmap çıktısını analiz et")
        
        print(f"\n{M}[TARAMA ARAÇLARI]{X}\n")
        print(f"{Y}[B] {W}PORT TARAMA ARAÇLARI{X} (Tools 2-10)")
        print(f"{Y}[C] {W}WEB SCANNER ARAÇLARI{X} (Tools 11-20)")
        print(f"{Y}[D] {W}KRİPTO & NETWORK{X} (Tools 21-30)")
        print(f"{Y}[E] {W}BRUTE FORCE ARAÇLARI{X} (Tools 31-40)")
        print(f"{Y}[F] {W}VULNERABILITY TOOLS{X} (Tools 41-50)")
        print(f"{Y}[G] {W}ADVANCED SECURITY TOOLS{X} (Tools 51-80)")
        
        print(f"\n{M}[BİLGİ VE DESTEK]{X}\n")
        print(f"{Y}[H] {W}HAKKINDA{X} - Proje hakkında bilgi")
        print(f"{Y}[I] {W}İLETİŞİM{X} - İletişim bilgileri")
        print(f"{Y}[J] {W}ÖZELLİKLER{X} - Tüm özellikleri göster")
        print(f"{Y}[K] {W}LİSANS{X} - Lisans ve yasal uyarılar")
        
        print(f"\n{B}[0] {W}ÇIKIŞ{X}\n")
        
        choice = input(f"{R}THT{W}@{R}YERALTI{W}:~# {X}").strip().upper()
        
        if choice == 'A':
            module_nmap_file_analyzer()
        elif choice == 'B':
            show_port_scanner_menu()
        elif choice == 'C':
            show_web_scanner_menu()
        elif choice == 'D':
            show_crypto_network_menu()
        elif choice == 'E':
            show_bruteforce_menu()
        elif choice == 'F':
            show_vulnerability_menu()
        elif choice == 'G':
            show_advanced_menu()
        elif choice == 'H':
            show_about()
        elif choice == 'I':
            show_contact()
        elif choice == 'J':
            show_features()
        elif choice == 'K':
            show_license()
        elif choice in ['0', 'EXIT', 'QUIT']:
            clear()
            animasyon(f"\n{R}[!] Kapatılıyor... Güvende kal Commander!{X}\n", 0.05)
            sys.exit(0)
        else:
            print(f"{R}[!] Geçersiz seçim!{X}")
            time.sleep(1)

# =====================================================================
# 🚀 PROGRAM BAŞLANGICI
# =====================================================================

if __name__ == "__main__":
    try:
        show_main_menu()
    except KeyboardInterrupt:
        print(f"\n{R}[!] Program kapatılıyor...{X}")
        sys.exit(0)
    except Exception as e:
        print(f"{R}[!] Bir hata oluştu: {e}{X}")
        sys.exit(1)
