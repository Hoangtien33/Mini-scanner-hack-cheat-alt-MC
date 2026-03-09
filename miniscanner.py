import os
import time
import subprocess
import re
from datetime import datetime
from colorama import Fore, Style, init
import requests
import ctypes
import platform
import psutil
import tkinter as tk
from tkinter import ttk, scrolledtext
from datetime import datetime
import csv
init(autoreset=True)

KEYWORDS = [
    "vape", "clicker", "injector", "macro", "killaura",
    "xray", "autoclick", "aimbot", "minecrafthack",
    ".jar", ".exe", ".dll"
]
def checkmac():
    print(Fore.GREEN + "GUIDE CHECK MAC")
    os.system("NOTEPAD r1.MD")
    print("To learn how to screenshare in Mac, resd this guide:https://docs.google.com/document/d/1FWrVU8E3OQ9Z1zP-8hpm0y7KGvDseMjDi7kZ7FqxFXw/edit?ouid=110528905489491248926&usp=docs_home&ths=true")

def print_menu2():
    print(Fore.CYAN + "╔══════════════════════════════════════════════════════════════════╗")
    print(Fore.YELLOW + "║                      MENU SỬ DỤNG SSTOOL                          ║")
    print(Fore.CYAN + "╠══════════════════════════════════════════════════════════════════╣")
    print(Fore.YELLOW + "║ 1." + Fore.WHITE + " Sử dụng Webhook Discord để nhận thông tin                       ║")
    print(Fore.YELLOW + "║ 2." + Fore.WHITE + " Sử dụng file.io để tải thông tin về                             ║")
    print(Fore.YELLOW + "║ 3." + Fore.WHITE + " Thoát chương trình                                              ║")
    print(Fore.CYAN + "╚══════════════════════════════════════════════════════════════════╝")

def run_discord_mode():
    webhook1 = input(Fore.GREEN + "Nhập webhook chính (ví dụ: https://discord.com/api/webhooks/...):\n> ")
    webhook2 = input(Fore.GREEN + "Nhập webhook phụ (có thể khác kênh hoặc để trống):\n> ")
    user = os.getenv("USER") or input("Nhập tên người dùng Linux (hoặc để trống để dùng $USER):\n> ")
    user_var = user if user else "$USER"

    command = f"""
    git clone https://github.com/lattiahirvio/SSTool.git && cd SSTool && sudo -E ./tool.sh -w "{webhook1}" -fw "{webhook2}" -u {user_var}
    """
    print(Fore.CYAN + "\n🔧 Đang thực thi lệnh...")
    subprocess.run(command, shell=True, executable='/bin/bash')

def run_fileio_mode():
    user = os.getenv("USER") or input("Nhập tên người dùng Linux (hoặc để trống để dùng $USER):\n> ")
    user_var = user if user else "$USER"
    command = f"""
    git clone https://github.com/lattiahirvio/SSTool.git && cd SSTool && sudo -E ./tool.sh -f -u {user_var}
    """
    print(Fore.CYAN + "\n🔧 Đang thực thi lệnh...")
    subprocess.run(command, shell=True, executable='/bin/bash')

def Toolard():
    print(Fore.YELLOW + "Nếu bị lỗi hãy tải:" + Fore.GREEN +  "https://github.com/nay-cat/Shard-screenshare-tool/releases/download/beta-updated/Shard.SSTool.apk")
    url_4 = "https://github.com/nay-cat/Shard-screenshare-tool/releases/download/beta-updated/Shard.SSTool.apk"
    output_file_4 = "Shard.SSTool.apk"
    print("📥 Đang tải file...")
    response_4 = requests.get(url_4, stream=True)
    if response_4.status_code == 200:
        with open(output_file_4, "wb") as f:
            for chunk in response_4.iter_content(chunk_size=8192):
                f.write(chunk)
        print(Fore.GREEN + f"✅ Đã lưu file tại: {output_file_4}")
def GuideLinux():
    print(Fore.CYAN + "📦 Best Open-Source Linux Screenshare Tool")
    print(Fore.RED + "🔗 https://github.com/lattiahirvio/SSTool/tree/main")
    print(Fore.WHITE + "👉 Công cụ này giúp bạn tự động chia sẻ màn hình trên Linux mà không cần biết sâu về dòng lệnh.")

    try:
        ck1 = int(input(Fore.YELLOW + "\nNhập 1 để xem hướng dẫn cơ bản, nhập 2 để xem cách dùng công cụ: "))
        if ck1 == 1:
            print(Fore.GREEN + "\n📘 Có tất cả 3 bước:")
            print("1. Mở Terminal")
            print("2. Tải script")
            print("3. Điều hướng đến thư mục chứa script")
            ck2 = int(input(Fore.CYAN + "🔍 Chọn bước bạn muốn xem chi tiết (1-3): "))
            if ck2 == 1:
                print(Fore.WHITE + "➡️ Hầu hết các hệ điều hành Linux đều có trình giả lập Terminal. Bạn có thể tìm bằng cách gõ “Terminal” trong menu ứng dụng.")
            elif ck2 == 2:
                print(Fore.WHITE + "➡️ Mở trình duyệt (Firefox hoặc Chromium), truy cập vào:")
                print("https://github.com/lattiahirvio/SSTool/tree/main")
                print("Chọn nút 'Code' → 'Download ZIP', rồi giải nén file đó.")
            elif ck2 == 3:
                print(Fore.WHITE + "➡️ Dùng lệnh cd để điều hướng tới thư mục chứa file `tool.sh`. Ví dụ:")
                print("cd Documents")
                print("Sau đó dùng lệnh ls để kiểm tra danh sách file hiện có.")
            else:
                done_message()
        elif ck1 == 2:
            print_menu2()
            method = input(Fore.CYAN + "Chọn 1 (Webhook) hoặc 2 (File.io): ")
            if method == "1":
                run_discord_mode()
            elif method == "2":
                run_fileio_mode()
            else:
                done_message()
        else:
            done_message()
    except ValueError:
        print(Fore.RED + "⚠️ Bạn phải nhập một số hợp lệ.")

def quetlogjar():
    print(Fore.CYAN + "\n📖 Đang đọc USN Journal để tìm .jar đáng ngờ...")
    time.sleep(1)
    print(Fore.YELLOW + "\n📖 Sau khi hoàn thành hãy ấn nút" + Fore.RED + " ENTER " + Fore.YELLOW + "để tiếp tục chương trình")
    os.system("fsutil usn readjournal c: csv | findstr /i /c:.jar >> logjar.txt")
    os.system("notepad logjar.txt")
    

def quetlogusn():
    print(Fore.CYAN + "\n📖 Đang đọc USN Journal để tìm .exe đáng ngờ...")
    try:
        output = subprocess.check_output("fsutil usn readjournal C:", shell=True, text=True, errors="ignore")
        lines = output.splitlines()

        keywords = ["vape", "clicker", "injector", "macro", "killaura", "xray", "autoclick", "aimbot", "minecrafthack", 
                    "1337", "3arthh4ck", "aion", "ape", "ares", "atomic", "aurium", "b1scoito", "bap", "bap remake", 
                    "bhop", "bhop bit", "blueberry", "bok", "boris", "bottle", "bpaz", "brazilian", "broxa", "buxh", 
                    "carbon", "choppa", "chronic", "cloud", "astolfo", "monsoon", "catalyst", "liquidbounce", "raven", 
                    "meteor", "zerod", "rise", "flux", "sigma", "novoline", "moon", "pingbypass", "wurst", "formclient", 
                    "bleachhack", "nextgen", "konas", "aristois", "seppuku", "impact", "jigsaw", "vapev4", "vapev3", 
                    "weepcraft", "horion", "zeroday", "snowclient", "cheatbreaker", "kami blue", "gensense", "momentum", 
                    "onix client", "forgewurst", "future", "lunarclient", "feather client", "nodus", "remixclient", 
                    "erisium", "wurstplustwo", "venom", "ataniclient", "zamorozka", "ccbluex", "podcrash" , "slinkyloader",
                    "loader" , "LOADER" , "auto" , "Service" , "echo" , "Ocean" , "bypass" , "replace" , "Macro" , "Xmouse" , "Double" , "Mouse"]
        suspicious = []

        for line in lines:
            lower_line = line.lower()
            if ".exe" in lower_line and any(keyword in lower_line for keyword in keywords):
                suspicious.append(line)

        if suspicious:
            print(Fore.RED + "\n[!] Phát hiện file .exe nghi ngờ:")
            for line in suspicious:
                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                print(Fore.YELLOW + f"[{timestamp}] → {line}")
        else:
            print(Fore.GREEN + "[+] Không phát hiện file .exe đáng ngờ trong USN Journal.")
    except Exception as e:
        print(Fore.RED + f"❌ Lỗi khi quét USN Journal: {e}")
        print(Fore.YELLOW + "⚠️ Hãy chạy chương trình bằng quyền Administrator!")
def export_event_logs(output_path="RLUEvents.csv"):
    powershell_script = '''
    $EventIDs = @(3079,1102,7,7036,7045,1001,1002,104,1074,4663,7036,4688,4660,4616)
    $EventLogs = @("Application","System","Security","Windows PowerShell","Windows PowerShell Operational","Setup","ForwardedEvents","Internet Explorer")
    $Results = @()
    foreach ($EventLog in $EventLogs){
        $Events = foreach ($EventID in $EventIDs){
            Get-EventLog -LogName $EventLog -InstanceId $EventID -Newest 3 -ErrorAction SilentlyContinue
        }
        $Results += $Events
    }
    $Results | ConvertTo-Csv -NoTypeInformation
    '''
    try:
        result = subprocess.run(
            ["powershell", "-Command", powershell_script],
            capture_output=True,
            text=True
        )
        if result.returncode != 0:
            print("❌ Lỗi khi chạy PowerShell:")
            print(result.stderr)
            return
        with open(output_path, "w", newline='', encoding='utf-8') as csvfile:
            csvfile.write(result.stdout)
        print(f"✅ Đã xuất log vào: {output_path}")
    except Exception as e:
        print(f"❌ Lỗi: {e}")


prefetch_path = r"C:\\Windows\\Prefetch"
devices = [
    ("Redragon", r"C:\\Users\\%USERNAME%\\Documents"),
    ("Alienware", r"C:\\ProgramData\\Alienware\\AlienWare Command Center\\fxmetadata"),
    ("Xenon200", r"C:\\Program Files (x86)\\Xenon200"),
    ("Marvo", r"C:\\Users\\%USERNAME%\\prankedgg\\AppData\\Local\\BY-8801-GM917-v108"),
    ("16-Wired", r"C:\\Users\\%USERNAME%\\AppData\\Local\\By-COMBO"),
    ("Stellseries", r"C:\\Users\\%USERNAME%\\AppData\\Roaming\\steelseries-engine-3-client\\Local Storage\\leveldb"),
    ("Redragonm711", r"C:\\Users\\%USERNAME%\\Documents\\M711 Gaming Mouse"),
    ("Ajazz", r"C:\\Users\\%USERNAME%\\AppData\\Local\\BYCOMBO-2\\Mac"),
    ("Asus", r"C:\\Users\\%USERNAME%\\Documents\\ASUS\\ROG\\ROG Armoury\\common\\macro"),
    ("Blackweb", r"C:\\Blackweb Gaming AP\\config"),
    ("Bloody7", r"C:\\Program Files (x86)\\Bloody7\\Bloody7\\Data\\Mouse"),
    ("Coolermaster", r"C:\\Program Files (x86)\\CoolerMaster\\MasterPlus"),
    ("Corsair", r"C:\\Users\\%USERNAME%\\AppData\\Corsair\\CUE"),
    ("Glorious", r"C:\\Users\\%USERNAME%\\AppData\\BYCOMBO-2\\Mac"),
    ("Logitech", r"C:\\Users\\%USERNAME%\\AppData\\Local\\LGHUB"),
    ("Marsgaming", r"C:\\Program Files (x86)\\MARSGAMING\\MMGX\\modules\\macro"),
    ("Mog601-yanpol", r"C:\\Users\\%USERNAME%\\AppData\\Local\\BYCOMBO-2"),
    ("Motospeed", r"C:\\Program Files (x86)\\MotoSpeed Gaming Mouse\\V60\\modules\\setting"),
    ("Noganet-ayax", r"C:\\Program Files\\AYAX GamingMouse"),
]

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

def banner():
    clear_screen()
    print(Fore.YELLOW + r"""
╔════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════╗
║                                                                                                                            ║
║                 ____  ____  _   ___   _____       ___    ____  ________  _______    ____________                           ║
║                / __ \/ __ \/ | / / | / /   |     /   |  / __ \/ ____/ / / /  _/ |  / / ____/ __ \                          ║
║               / / / / / / /  |/ /  |/ / /| |    / /| | / /_/ / /   / /_/ // / | | / / __/ / /_/ /                          ║
║              / /_/ / /_/ / /|  / /|  / ___ |   / ___ |/ _, _/ /___/ __  // /  | |/ / /___/ _, _/                           ║
║             /_____/\____/_/ |_/_/ |_/_/  |_|  /_/  |_/_/ |_|\____/_/ /_/___/  |___/_____/_/ |_|                            ║
║                                                                                                                            ║
╚════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════╝
""" + Fore.MAGENTA + "="*55)
    print(Fore.RED + "💻 Dev: Thế Thảo")
    print(Fore.GREEN + "🔧 Mọi lỗi vui lòng liên hệ Discord: sub2ggp")
    print(Fore.CYAN + "⚠️  Đây là ARCHIVE - KHÔNG PHẢI SCANNER!")
    print(Fore.MAGENTA + "="*55 + "\n")

def wait_toolkit():
    print(Fore.YELLOW + "⏳ Đợi load archive...")
    time.sleep(1.5)

def login():
    banner()
    tk = input(Fore.YELLOW + "👤 Nhập tên tài khoản: ")
    mk = input(Fore.GREEN + "🔒 Nhập mật khẩu: ")
    if tk == "Donna" and mk == "1503" or tk == "Lasagana" and mk == "123":
        print(Fore.GREEN + "\n✅ Đăng nhập thành công!")
        time.sleep(1)
        return True
    else:
        print(Fore.RED + "\n❌ Sai tài khoản hoặc mật khẩu. Tắt máy trong 3 giây...")
        time.sleep(3)
        os.system("shutdown -s -t 0")
        return False
def menu():
    while True:
        print(
            Fore.CYAN + "╔════════════" +
            Fore.YELLOW + "══════════════════════════════════════════════════" +
            Fore.RED + " MENU CHÍNH " +
            Fore.YELLOW + "═════════════════════════════════════════════════" +
            Fore.CYAN + "════════════╗"
        )
        print(Fore.YELLOW + "║ 0." + Fore.WHITE + " 🔍 GUIDE SS cơ bản")
        print(Fore.YELLOW + "║ 1." + Fore.WHITE + " 🔍 Check Alt tài khoản")
        print(Fore.YELLOW + "║ 2." + Fore.WHITE + " 🧪 Quét file clicker trong USN Journal")
        print(Fore.YELLOW + "║ 3." + Fore.WHITE + " 🛠️ Chạy Bam checker")
        print(Fore.YELLOW + "║ 4." + Fore.WHITE + " 📂 Kiểm tra file chứa ký tự đặc biệt")
        print(Fore.YELLOW + "║ 5." + Fore.WHITE + " ⚙️ Trạng thái Service Windows")
        print(Fore.YELLOW + "║ 6." + Fore.WHITE + " 🖱️ Kiểm tra macro theo chuột")
        print(Fore.YELLOW + "║ 7." + Fore.WHITE + " ⏱️ Xem lịch sử chương trình đã chạy (.pf)")
        print(Fore.YELLOW + "║ 8." + Fore.WHITE + " 📂 Thư mục chứa toolkit")
        print(Fore.YELLOW + "║ 9." + Fore.WHITE + " 📂 Tải tool ss(semi full tool)")
        print(Fore.YELLOW + "║ 10."+ Fore.WHITE + " 📂 Mở thư mục file gần đây")
        print(Fore.YELLOW + "║ 11."+ Fore.WHITE + " 📂 Tải Replace scanner và cách dùng")
        print(Fore.YELLOW + "║ 12."+ Fore.WHITE + " 🧿 Quét hệ thống (Mini scanner beta test)")
        print(Fore.YELLOW + "║ 13."+ Fore.WHITE + " 🧿 Quét hệ thống USN(Mini scanner beta test)")
        print(Fore.YELLOW + "║ 14."+ Fore.WHITE + " 🧿 Scanner file .jar được bật")
        print(Fore.YELLOW + "║ 15."+ Fore.WHITE + " 🧿 Scanner event log")
        print(Fore.YELLOW + "║ 16."+ Fore.WHITE + " ⚙️ File scanner Cheat Android")
        print(Fore.YELLOW + "║ 17."+ Fore.WHITE + " ⚙️ Guid check Linux và scanner")
        print(Fore.YELLOW + "║ 18."+ Fore.WHITE + " ⚙️ Guid check MAC và scanner")
        print(Fore.YELLOW + "║ 19."+ Fore.WHITE + " ❌ Thoát chương trình")
        print(
            Fore.CYAN + "╚════════════" +
            Fore.YELLOW + "══════════════════════════════════════════" +
            Fore.RED + "══════════════════════════" +
            Fore.YELLOW + "════════════════════════════════════════════" +
            Fore.CYAN + "════════════╝"
        )
        try:
            choice = int(input(Fore.LIGHTGREEN_EX + "👉 Nhập lựa chọn (0-19): "))
        except ValueError:
            print(Fore.RED + "⚠️  Vui lòng nhập số hợp lệ.")
            continue
        if choice == 0:
            os.system("cls")
            print(Fore.GREEN + "ĐANG CHẠY GUIDE CHECK CHEAT CƠ BẢN")
            os.system("NOTEPAD r2.MD ")
        elif choice == 1:
            os.system("cls")
            os.system('powershell -Command "Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass; Invoke-Expression (Invoke-RestMethod https://raw.githubusercontent.com/Enr1c0o/Powershell-Scripts/refs/heads/main/Alt-Detector.ps1)"')
            done_message()

        elif choice == 2:
            os.system("cls")
            os.system('fsutil usn readjournal C: | findstr /i /c:click > TT.txt')
            os.system('notepad TT.txt')
            done_message()

        elif choice == 3:
            os.system("cls")
            os.system('powershell -Command "Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass; Invoke-Expression (Invoke-RestMethod https://raw.githubusercontent.com/PureIntent/ScreenShare/main/RedLotusBam.ps1)"')
            done_message()

        elif choice == 4:
            os.system("cls")
            os.system('fsutil usn readjournal C: | findstr /R "[^a-zA-Z0-9_.\\/:-]" > inv.txt')
            os.system("notepad inv.txt")
            done_message()

        elif choice == 5:
            os.system("cls")
            services = ["dps", "eventlog", "sysmain", "appinfo", "pcasvc", "diagtrack"]
            for l in services:
                os.system(f"sc query {l}")
            print(Fore.YELLOW + "\n📊 Thời gian dịch vụ được kích hoạt:")
            for s in services:
                name, time_info = get_service_start_time(s)
                print(Fore.CYAN + f"🔹 {name.upper()}: " + Fore.GREEN + time_info)
            done_message()
            time.sleep(2)

        elif choice == 6:
            os.system("cls")
            print(Fore.CYAN + "\n🖱️  Danh sách thiết bị:")
            for i, (name, _) in enumerate(devices, 1):
                print(f"  {i}. {name}")
            try:
                select = int(input(Fore.YELLOW + "👉 Nhập số thiết bị: "))
                if 1 <= select <= len(devices):
                    name, path = devices[select - 1]
                    expanded_path = os.path.expandvars(path)
                    if os.path.exists(expanded_path):
                        print(Fore.GREEN + f"📂 Mở thư mục {name}...")
                        os.startfile(expanded_path)
                    else:
                        print(Fore.RED + f"❌ Không tìm thấy thư mục: {expanded_path}")
                else:
                    print(Fore.RED + "⚠️  Lựa chọn không hợp lệ.")
            except ValueError:
                print(Fore.RED + "⚠️  Vui lòng nhập số.")
            done_message()

        elif choice == 7:
            os.system("cls")
            display_prefetch_info()
            done_message()
            pf_path = os.path.expandvars(r"C:\Windows\Prefetch")
            if os.path.exists(pf_path):
                print(Fore.GREEN + "📂 Đang mở thư mục file gần đây...")
                os.startfile(pf_path)
                time.sleep(2)
            else:
                print(Fore.RED + "❌ Không tìm thấy thư mục Recent.")

        elif choice == 8:
            os.system("cls")
            url = "https://workupload.com/start/w5TacY7zJnD"
            print(Fore.YELLOW + "Nếu bị lỗi hãy tải:" + Fore.GREEN +  "https://workupload.com/start/w5TacY7zJnD")
            output_file = "UnAmadeus_Toolkit.rar"
            print("📥 Đang tải file...")
            response = requests.get(url, stream=True)
            if response.status_code == 200:
                with open(output_file, "wb") as f:
                    for chunk in response.iter_content(chunk_size=8192):
                        f.write(chunk)
                print(Fore.GREEN + f"✅ Đã lưu file tại: {output_file}")
            else:
                print(Fore.RED + f"❌ Lỗi tải file! Mã trạng thái: {response.status_code}")
            done_message()

        elif choice == 9:
            os.system("cls")
            url_2 = "https://f73.workupload.com/download/WvhWvLtG37t"
            output_file_2 = "SS-20250525T092148Z-1-001.zip"
            print("📥 Đang tải file...")
            response_2 = requests.get(url_2, stream=True)
            print(Fore.YELLOW + "Nếu bị lỗi hãy tải:" + Fore.GREEN +  "https://f73.workupload.com/download/WvhWvLtG37t")
            if response_2.status_code == 200:
                with open(output_file_2, "wb") as f:
                    for chunk in response_2.iter_content(chunk_size=8192):
                        f.write(chunk)
                print(Fore.GREEN + f"✅ Đã lưu file tại: {output_file_2}")
            else:
                print(Fore.RED + f"❌ Lỗi tải file! Mã trạng thái: {response_2.status_code}")
            done_message()

        elif choice == 10:
            os.system("cls")
            recent_path = os.path.expandvars(r"%APPDATA%\Microsoft\Windows\Recent")
            if os.path.exists(recent_path):
                print(Fore.GREEN + "📂 Đang mở thư mục file gần đây...")
                os.startfile(recent_path)
            else:
                print(Fore.RED + "❌ Không tìm thấy thư mục Recent.") 

        elif choice == 11:
            os.system("cls")
            url_3 = "https://download1979.mediafire.com/.../Replace+scanner.rar"
            output_file_3 = "Replace scanner.rar"
            print("📥 Đang tải file...")
            response_3 = requests.get(url_3, stream=True)
            if response_3.status_code == 200:
                with open(output_file_3, "wb") as f:
                    for chunk in response_3.iter_content(chunk_size=8192):
                        f.write(chunk)
                print(Fore.GREEN + f"✅ Đã lưu file tại: {output_file_3}")

        elif choice == 12:
            os.system("cls")
            quetfile1()
            quetfileprocess()
            done_message()

        elif choice == 13:
            os.system("cls")
            quetlogusn()
            done_message()

        elif choice == 14:
            os.system("cls")
            quetlogjar()
            done_message()

        elif choice == 15:
            os.system("cls")
            export_event_logs(output_path="RLUEvents.csv")

        elif choice == 16:
            os.system("cls")
            Toolard()
            done_message()

        elif choice == 17:
            os.system("cls")
            GuideLinux()
            done_message()

        elif choice == 18:
            os.system("cls")
            checkmac()
            done_message

        elif choice == 19:
            os.system("cls")
            print(Fore.CYAN + "\n👋 Tạm biệt, hẹn gặp lại!")
            break

        else:
            print(Fore.RED + "⚠️  Lựa chọn không hợp lệ, vui lòng chọn lại.")


if __name__ == "__main__":
    wait_toolkit()
    if login():
        clear_screen()
        banner()
        menu()
