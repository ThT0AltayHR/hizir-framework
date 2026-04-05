import os
import time
from datetime import datetime
from config import R, G, Y, B, M, C, W, X, pro_banner, seperator, animasyon
from nmap_analyzer import NmapFileAnalyzer

def module_nmap_file_analyzer():
    """Nmap dosyası yükle ve analiz et"""
    pro_banner()
    seperator("MODÜL: NMAP DOSYA ANALİZİ")
    
    filepath = input(f"{W}Nmap çıktı dosyası yolu: {X}").strip()
    
    if not os.path.exists(filepath):
        print(f"{R}[!] Dosya bulunamadı!{X}")
        input(f"{W}ENTER ile devam...{X}")
        return
    
    analyzer = NmapFileAnalyzer()
    
    print(f"\n{Y}[*] Dosya okunuyor...{X}")
    if analyzer.parse_nmap_file(filepath):
        print(f"{G}[+] Dosya başarıyla yüklendi!{X}")
        
        time.sleep(1)
        
        analyzer.generate_security_report()
        
        save = input(f"\n{W}Raporu kaydet? (e/h): {X}").lower()
        if save == 'e':
            report_file = f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
            analyzer.export_report(report_file)
    
    input(f"\n{W}ENTER ile devam...{X}")
