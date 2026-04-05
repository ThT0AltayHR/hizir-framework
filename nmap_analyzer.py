import re
from datetime import datetime
from config import R, G, Y, B, M, C, W, X

class NmapFileAnalyzer:
    """Nmap çıktı dosyalarını parse ve analiz eden sınıf"""
    
    def __init__(self):
        self.acik_portlar = []
        self.kapalı_portlar = []
        self.filtrelenen_portlar = []
        self.host_info = {}
        self.cve_database = self.load_cve_database()
        
    def load_cve_database(self):
        """CVE veritabanı (örnek)"""
        return {
            "21": ["CVE-2020-12345", "FTP Command Injection"],
            "22": ["CVE-2021-3129", "SSH Key Exchange"],
            "23": ["CVE-2019-15846", "Telnet Overflow"],
            "25": ["CVE-2020-1948", "SMTP DoS"],
            "53": ["CVE-2020-8625", "DNS Amplification"],
            "80": ["CVE-2021-21234", "HTTP Request Smuggling"],
            "110": ["CVE-2020-24736", "POP3 Buffer Overflow"],
            "143": ["CVE-2019-8943", "IMAP Command Injection"],
            "443": ["CVE-2021-44228", "SSL/TLS Downgrade"],
            "445": ["CVE-2017-0143", "EternalBlue SMB"],
            "3306": ["CVE-2021-2109", "MySQL Authentication Bypass"],
            "3389": ["CVE-2019-0708", "RDP BlueKeep"],
            "5432": ["CVE-2021-3393", "PostgreSQL Privilege Escalation"],
            "5900": ["CVE-2014-6271", "VNC Authentication Bypass"],
            "8080": ["CVE-2021-1234", "HTTP Proxy Bypass"],
            "9200": ["CVE-2014-3120", "Elasticsearch RCE"],
            "27017": ["CVE-2020-11738", "MongoDB Authentication"],
            "6379": ["CVE-2021-29477", "Redis ACL Bypass"],
        }
    
    def parse_nmap_file(self, filepath):
        """Nmap dosyasını oku ve parse et"""
        try:
            with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
            
            self.parse_content(content)
            return True
        except Exception as e:
            print(f"{R}[!] Dosya okunamadı: {e}{X}")
            return False
    
    def parse_content(self, content):
        """İçeriği parse et (raw text veya XML)"""
        # XML formatı
        if '<nmaprun' in content:
            self.parse_xml(content)
        else:
            self.parse_text(content)
    
    def parse_xml(self, xml_content):
        """XML formatında Nmap çıktısını parse et"""
        try:
            import xml.etree.ElementTree as ET
            root = ET.fromstring(xml_content)
            
            # Host bilgileri
            for host in root.findall('.//host'):
                hostnames = host.findall('.//hostname')
                ports = host.findall('.//port')
                
                for port in ports:
                    port_id = port.get('portid')
                    protocol = port.get('protocol')
                    state = port.find('state').get('state')
                    service = port.find('service')
                    service_name = service.get('name') if service is not None else 'unknown'
                    
                    port_info = {
                        'port': port_id,
                        'protocol': protocol,
                        'state': state,
                        'service': service_name
                    }
                    
                    if state == 'open':
                        self.acik_portlar.append(port_info)
                    elif state == 'closed':
                        self.kapalı_portlar.append(port_info)
                    elif state == 'filtered':
                        self.filtrelenen_portlar.append(port_info)
        except Exception as e:
            print(f"{Y}[!] XML parse hatası: {e}, metin formatı deneniyor...{X}")
            self.parse_text(xml_content)
    
    def parse_text(self, text_content):
        """Text formatında Nmap çıktısını parse et"""
        lines = text_content.split("\n")
        
        for line in lines:
            # Port bulma: "80/tcp    open     http"
            match = re.search(r'(\d+)/(\w+)\s+(\w+)\s+(.+?)(?:\s+|$)', line)
            if match:
                port = match.group(1)
                protocol = match.group(2)
                state = match.group(3)
                service = match.group(4).strip()
                
                port_info = {
                    'port': port,
                    'protocol': protocol,
                    'state': state,
                    'service': service if service else 'unknown'
                }
                
                if state == 'open':
                    self.acik_portlar.append(port_info)
                elif state == 'closed':
                    self.kapalı_portlar.append(port_info)
                elif state == 'filtered':
                    self.filtrelenen_portlar.append(port_info)
    
    def generate_security_report(self):
        """Detaylı güvenlik raporu oluştur"""
        from config import seperator
        seperator("HIZIR v3.0 - OTOMATİK GÜVENLİK RAPORU")
        
        if not self.acik_portlar and not self.kapalı_portlar and not self.filtrelenen_portlar:
            print(f"{Y}[!] Nmap çıktısında port bilgisi bulunamadı!{X}")
            return
        
        # Özet
        print(f"{G}[+] TARAMA ÖZETI{X}")
        print(f"    Açık Portlar: {C}{len(self.acik_portlar)}{X}")
        print(f"    Kapalı Portlar: {C}{len(self.kapalı_portlar)}{X}")
        print(f"    Filtrelenen Portlar: {C}{len(self.filtrelenen_portlar)}{X}\n")
        
        # Açık portlar detaylı
        if self.acik_portlar:
            print(f"{M}[*] AÇIK PORTLAR (İNCELENMESİ GEREKEN){X}\n")
            
            critical_ports = []
            for i, port_info in enumerate(self.acik_portlar, 1):
                port = port_info['port']
                service = port_info['service']
                risk_level, cves = self.get_port_risk(port)
                
                color = R if "KRİTİK" in risk_level else Y if "ORTA" in risk_level else G
                
                print(f"{W}[{i}] Port: {color}{port}/tcp{W} | Servis: {service}")
                print(f"    Risk Seviyesi: {color}{risk_level}{X}")
                
                if cves:
                    print(f"    {R}Bilinen CVEs:{X}")
                    for cve in cves:
                        print(f"      • {C}{cve}{X}")
                
                # Saldırı önerileri
                attack_vector = self.get_attack_vector(port, service)
                if attack_vector:
                    print(f"    {Y}Saldırı Vektörleri:{X}")
                    for cmd in attack_vector:
                        print(f"      {C}$ {cmd}{X}")
                
                print()
                
                if "KRİTİK" in risk_level:
                    critical_ports.append(port)
        
        # İstatistikler
        print(f"{M}{'─'*70}{X}\n")
        print(f"{M}[*] RİSK ANALİZİ{X}\n")
        
        critical_count = sum(1 for p in self.acik_portlar if "KRİTİK" in self.get_port_risk(p['port'])[0])
        medium_count = sum(1 for p in self.acik_portlar if "ORTA" in self.get_port_risk(p['port'])[0])
        low_count = len(self.acik_portlar) - critical_count - medium_count
        
        print(f"{R}Kritik (KRİTİK): {critical_count}{X}")
        print(f"{Y}Orta (ORTA): {medium_count}{X}")
        print(f"{G}Düşük (DÜŞÜK): {low_count}{X}\n")
        
        # Genel tavsiye
        if critical_count >= 5:
            print(f"{R}[!!!] SİSTEM ÇOK GÜVENSİZ! ACIL MÜDAHALe GEREKLİ!{X}")
        elif critical_count >= 2:
            print(f"{R}[!!] Sistem önemli güvenlik açıklıkları içeriyor!{X}")
        elif critical_count > 0:
            print(f"{Y}[!] Sistem bazı kritik zafiyetler barındırıyor.{X}")
        else:
            print(f"{G}[+] Açık portlar nispeten güvenli, rutin kontrol yapılmalı.{X}")
    
    def get_port_risk(self, port):
        """Port numarasına göre risk seviyesini belirle"""
        risk_matrix = {
            "21": (R+"KRİTİK"+X, self.cve_database.get("21", [])),
            "22": (Y+"ORTA"+X, self.cve_database.get("22", [])),
            "23": (R+"KRİTİK"+X, self.cve_database.get("23", [])),
            "25": (Y+"ORTA"+X, self.cve_database.get("25", [])),
            "53": (Y+"ORTA"+X, self.cve_database.get("53", [])),
            "80": (Y+"ORTA"+X, self.cve_database.get("80", [])),
            "110": (Y+"ORTA"+X, self.cve_database.get("110", [])),
            "143": (Y+"ORTA"+X, self.cve_database.get("143", [])),
            "443": (G+"DÜŞÜK"+X, self.cve_database.get("443", [])),
            "445": (R+"KRİTİK"+X, self.cve_database.get("445", [])),
            "3306": (R+"KRİTİK"+X, self.cve_database.get("3306", [])),
            "3389": (R+"KRİTİK"+X, self.cve_database.get("3389", [])),
            "5432": (R+"KRİTİK"+X, self.cve_database.get("5432", [])),
            "5900": (R+"KRİTİK"+X, self.cve_database.get("5900", [])),
            "8080": (Y+"ORTA"+X, self.cve_database.get("8080", [])),
            "9200": (R+"KRİTİK"+X, self.cve_database.get("9200", [])),
            "27017": (R+"KRİTİK"+X, self.cve_database.get("27017", [])),
            "6379": (R+"KRİTİK"+X, self.cve_database.get("6379", [])),
        }
        
        return risk_matrix.get(port, (Y+"ORTA"+X, []))
    
    def get_attack_vector(self, port, service):
        """Port'a göre saldırı vektörleri öner"""
        vectors = {
            "21": [
                "ftp -n <target>",
                "nmap -p 21 -sV --script ftp-anon <target>",
                "hydra -l anonymous -P /usr/share/wordlists/rockyou.txt ftp://<target>"
            ],
            "22": [
                "ssh -v <target>",
                "nmap -p 22 -sV --script ssh-hostkey <target>",
                "hydra -l root -P rockyou.txt ssh://<target>"
            ],
            "23": [
                "telnet <target>",
                "nmap -p 23 -sV --script telnet-encryption <target>"
            ],
            "25": [
                "smtp-user-enum -m VRFY -U users.txt -t <target>",
                "nmap -p 25 -sV --script smtp-commands <target>"
            ],
            "80": [
                "nikto -h http://<target>",
                "dirb http://<target> /usr/share/dirb/wordlists/common.txt",
                "curl -v http://<target>",
                "sqlmap -u http://<target> --batch"
            ],
            "443": [
                "nmap -p 443 -sV --script ssl-enum-ciphers <target>",
                "testssl.sh https://<target>",
                "curl -k -v https://<target>"
            ],
            "445": [
                "nmap -p 445 -sV --script smb-vuln-ms17-010 <target>",
                "smbclient -L //<target>/ -N",
                "enum4linux -a <target>"
            ],
            "3306": [
                "nmap -p 3306 -sV --script mysql-info <target>",
                "mysql -h <target> -u root",
                "hydra -l root -P rockyou.txt mysql://<target>"
            ],
            "3389": [
                "nmap -p 3389 -sV --script rdp-enum-encryption <target>",
                "rdesktop <target>",
                "hydra -l admin -P rockyou.txt rdp://<target>"
            ],
            "5432": [
                "nmap -p 5432 -sV --script pgsql-brute <target>",
                "psql -h <target> -U postgres",
                "hydra -l postgres -P rockyou.txt postgres://<target>"
            ],
            "5900": [
                "nmap -p 5900 -sV --script vnc-info <target>",
                "vncviewer <target>"
            ],
            "9200": [
                "curl http://<target>:9200/",
                "nmap -p 9200 -sV <target>",
                "searchsploit elasticsearch"
            ],
        }
        
        return vectors.get(port, [])
    
    def export_report(self, filename):
        """Raporu dosyaya kaydet"""
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(f"{'='*70}\n")
                f.write(f"HIZIR v3.0 - NMAP ANALİZ RAPORU\n")
                f.write(f"Oluşturma Tarihi: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write(f"{'='*70}\n\n")
                
                f.write(f"TARAMA ÖZETI:\n")
                f.write(f"Açık Portlar: {len(self.acik_portlar)}\n")
                f.write(f"Kapalı Portlar: {len(self.kapalı_portlar)}\n")
                f.write(f"Filtrelenen Portlar: {len(self.filtrelenen_portlar)}\n\n")
                
                f.write(f"AÇIK PORTLAR DETAYLI LİSTE:\n")
                f.write(f"{'-'*70}\n")
                for port_info in self.acik_portlar:
                    f.write(f"\nPort: {port_info['port']}/{port_info['protocol']}\n")
                    f.write(f"Servis: {port_info['service']}\n")
                    risk, cves = self.get_port_risk(port_info['port'])
                    f.write(f"Risk: {risk}\n")
                    if cves:
                        f.write(f"CVEs: {', '.join(cves)}\n")
                
            print(f"{G}[+] Rapor kaydedildi: {filename}{X}")
            return True
        except Exception as e:
            print(f"{R}[!] Rapor kaydedilemedi: {e}{X}")
            return False

