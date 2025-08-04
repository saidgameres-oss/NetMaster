#!/data/data/com.termux/files/usr/bin/python
import os
import sys
import time
from scapy.all import *
from colorama import Fore, Style

# التحقق من الروت
def check_root():
    if not os.path.exists('/system/bin/su'):
        print(Fore.RED + "✖ الروت غير مفعل! قم بتفعيله أولاً." + Style.RESET_ALL)
        sys.exit(1)

# القائمة الرئيسية
def main_menu():
    os.system('clear')
    print(Fore.CYAN + """
╔══════════════════════════════╗
║       [ NetMaster v1.0 ]     ║
║    أداة إدارة الشبكات بالروت   ║
╚══════════════════════════════╝
""" + Style.RESET_ALL)
    print(Fore.YELLOW + "1. كشف الأجهزة المتصلة")
    print("2. تسجيل حركة المرور (PCAP)")
    print("3. حظر جهاز عن طريق MAC")
    print("4. إنشاء نقطة اتصال افتراضية")
    print("5. تحليل الحزم المشبوهة")
    print("6. الخروج" + Style.RESET_ALL)
    choice = input("\nاختر الخيار: ")
    return choice

# كشف الأجهزة
def scan_devices():
    os.system('arp -a | grep wlan0')

# تسجيل حركة المرور
def capture_traffic():
    duration = input("المدة (ثانية): ")
    os.system(f'tcpdump -i wlan0 -w /sdcard/capture_{time.time()}.pcap -G {duration}')

# حظر الأجهزة
def block_device():
    mac = input("ادخل عنوان MAC: ")
    os.system(f'iptables -A FORWARD -m mac --mac-source {mac} -j DROP')

# إنشاء نقطة اتصال
def create_virtual_ap():
    ssid = input("اسم الشبكة (SSID): ")
    password = input("كلمة المرور (8+ أحرف): ")
    os.system(f'termux-wifi-enable false')
    os.system(f'netcfg wlan0 down')
    os.system(f'hostapd -B /data/data/com.termux/files/usr/etc/hostapd.conf -s {ssid} -p {password}')

if __name__ == "__main__":
    check_root()
    while True:
        choice = main_menu()
        if choice == '1': scan_devices()
        elif choice == '2': capture_traffic()
        elif choice == '3': block_device()
        elif choice == '4': create_virtual_ap()
        elif choice == '5': os.system('python packetscan.py')
        elif choice == '6': sys.exit()
        input("\nاضغط Enter للمتابعة...")
