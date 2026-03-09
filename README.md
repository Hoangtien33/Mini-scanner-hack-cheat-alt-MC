# MiniScanner Toolkit

MiniScanner Toolkit là một công cụ hỗ trợ **screenshare checking** dùng để kiểm tra hệ thống máy tính nhằm phát hiện dấu hiệu sử dụng cheat, macro hoặc phần mềm gian lận.  
Tool này chủ yếu được dùng trong **Minecraft screenshare hoặc kiểm tra gian lận game**.

⚠️ Lưu ý: Đây chỉ là **tool hỗ trợ kiểm tra thủ công**, không phải antivirus hay phần mềm bảo mật.

---

# Tính năng chính

## 1. Kiểm tra Alt Account
Sử dụng PowerShell script để phát hiện các tài khoản phụ hoặc dấu hiệu tài khoản alt.

## 2. Quét USN Journal
Đọc **USN Journal của Windows** để tìm các file đáng ngờ như:

- `.exe`
- `.jar`
- file có tên chứa keyword cheat

Các keyword được kiểm tra ví dụ:

- vape
- autoclick
- aimbot
- killaura
- xray
- injector
- macro
- clicker

---

## 3. Kiểm tra Macro Chuột

Tool có thể mở các thư mục cấu hình macro của nhiều hãng chuột gaming.

Danh sách thiết bị hỗ trợ:

- Logitech
- Corsair
- Redragon
- Steelseries
- Asus ROG
- Bloody
- CoolerMaster
- Mars Gaming
- Ajazz
- Xenon200
- Marvo
- Motospeed
- Noganet
- Blackweb

Mục đích là kiểm tra:

- macro click
- rapid fire
- auto click
- recoil macro

---

## 4. Kiểm tra Windows Services

Hiển thị trạng thái các service quan trọng của Windows:
dps
eventlog
sysmain
appinfo
pcasvc
diagtrack

Ngoài ra còn hiển thị **thời gian service được kích hoạt**.

---

## 5. Kiểm tra Prefetch

Xem lịch sử chương trình đã chạy thông qua:
C:\Windows\Prefetch

Prefetch giúp phát hiện:

- chương trình cheat
- loader
- macro tool
- injector

---

## 6. Kiểm tra Recent Files

Mở thư mục:
%APPDATA%\Microsoft\Windows\Recent

Giúp kiểm tra các file vừa mở gần đây.

---

## 7. Scanner Event Logs

Xuất các Windows Event Logs quan trọng sang file CSV.


---

## 8. Scanner File .jar

Đọc USN Journal để tìm các file `.jar` đáng ngờ.

Thường dùng để phát hiện:

- Minecraft hacked clients
- custom cheat jars

---

## 9. Mini System Scanner

Quét hệ thống để phát hiện:

- process đáng ngờ
- file cheat
- tool macro
- loader

---

## 10. Linux Screenshare Guide

Cung cấp hướng dẫn kiểm tra Linux thông qua tool open source:
https://github.com/lattiahirvio/SSTool

Tool hỗ trợ:

- screenshare Linux
- gửi log qua webhook
- upload file qua file.io

---

## 11. MacOS Guide

Có hướng dẫn kiểm tra MacOS khi screenshare.

---

## 12. Android Cheat Scanner

Tool có thể tải scanner APK để kiểm tra thiết bị Android.

---

# Menu chương trình

Sau khi chạy tool, menu chính sẽ hiển thị:
0 - Guide SS cơ bản
1 - Check Alt tài khoản
2 - Quét file clicker trong USN Journal
3 - Bam Checker
4 - Kiểm tra file có ký tự đặc biệt
5 - Trạng thái Windows Services
6 - Kiểm tra macro chuột
7 - Lịch sử chương trình (Prefetch)
8 - Thư mục toolkit
9 - Tải tool screenshare
10 - Mở thư mục Recent
11 - Replace Scanner
12 - Mini scanner hệ thống
13 - Scanner USN
14 - Scanner file .jar
15 - Scanner event log
16 - Scanner cheat Android
17 - Guide Linux
18 - Guide Mac
19 - Thoát

---

# Yêu cầu hệ thống

- Windows 10 / Windows 11
- Python 3.9+
- Quyền **Administrator**

---


---

# Yêu cầu hệ thống

- Windows 10 / Windows 11
- Python 3.9+
- Quyền **Administrator**

---

# Cài đặt

## 1. Clone repository

## 2. Cài thư viện
pip install colorama requests psutil

## 3. Chạy tool
py miniscanner.py

---

# Đăng nhập

Tool có hệ thống đăng nhập đơn giản.

Ví dụ:
User: Donna
Password: 1503

hoặc
User: Lasagana
Password: 123

---

# Cảnh báo

Tool này yêu cầu quyền **Administrator** để truy cập:

- USN Journal
- Event Logs
- System Services

Nếu không chạy bằng quyền admin, một số chức năng sẽ không hoạt động.

---

# Dev
hoangtien33

---

# Disclaimer

Tool này chỉ dùng cho mục đích:

- screenshare kiểm tra cheat
- kiểm tra hệ thống thủ công
- nghiên cứu bảo mật

Tao không chịu trách nhiệm cho việc sử dụng sai mục đích.
