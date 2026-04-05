import os, sys

# --- PROFESYONEL RENK PALETİ ---
R = '\033[31m'  # Kırmızı
G = '\033[32m'  # Yeşil
Y = '\033[33m'  # Sarı
B = '\033[34m'  # Mavi
M = '\033[35m'  # Mor
C = '\033[36m'  # Cyan
W = '\033[37m'  # Beyaz
X = '\033[0m'   # Reset

RAINBOW = [R, G, Y, B, M, C]

def clear(): 
    os.system('clear' if os.name == 'posix' else 'cls')

def animasyon(text, speed=0.03):
    import time, random
    for char in text:
        sys.stdout.write(random.choice(RAINBOW) + char)
        sys.stdout.flush()
        time.sleep(speed)
    print(X)

def pro_banner():
    clear()
    banner = rf"""
{R}             .---.
{R}            /     \
{R}           |  {W}* * {R}|       {W}THT @ YERALTI
{R}           |  {W} ^   {R}|      {W}ROOT ACCESS GRANTED
{R}            \ {W}---  {R}/
{R}          ___'---'___
{R}         /    {W}|V|{R}    \
{R}        /  /| {W}|A|{R} |\  \
{M}      HIZIR v3.0 - PENETRATION TESTING FRAMEWORK{X}
{C}         50+ TOOL - KAPSAMLI SECURITY SUITE{X}
    """
    print(banner)

def seperator(title=""):
    if title:
        print(f"\n{M}╔{'═'*70}╗{X}")
        print(f"{M}║{W} {title.center(68)}{M} ║{X}")
        print(f"{M}╚{'═'*70}╝{X}\n")
    else:
        print(f"{M}{'─'*72}{X}")
