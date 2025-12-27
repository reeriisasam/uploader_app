# 📱 โปรแกรมอัพโหลดวีดีโอ YouTube

โปรแกรมง่ายๆ สำหรับอัพโหลดวีดีโอไป YouTube โดยอัตโนมัติ

## 🚀 วิธีติดตั้ง

### 1. ติดตั้ง Python Packages
```bash
pip install -r requirements.txt
```

### 2. สร้าง Credentials
- ไปที่ https://console.cloud.google.com
- สร้าง Project ใหม่
- เปิด YouTube Data API v3
- สร้าง OAuth 2.0 Client ID (Desktop application)
- ดาวน์โหลดเป็น JSON
- เปลี่ยนชื่อเป็น `credentials.json` และวางในโฟลเดอร์นี้

## 📖 การใช้งาน

### 🎯 วิธีที่ 1: Desktop App (PySide6) - แนะนำ ⭐
```bash
pip install -r requirements_desktop.txt
python uploader_app.py
```
Modern UI ที่สวยงาม ขนาด Material Design
- ลาก-วาง ไฟล์ วิดีโอ
- ส่วนต่างๆ ชัดเจน
- แสดงความคืบหน้า แบบ realtime
- ปุ่มอัพโหลด ปิดใช้งาน ขณะกำลังอัพโหลด

### วิธีที่ 2: Desktop App (Tkinter) - ง่ายที่สุด
```bash
python uploader_app_tkinter.py
```
ใช้ได้เลย ไม่ต้องติดตั้ง หรือ เพิ่มเติม
- เหมาะสำหรับ ระบบที่มี resources น้อย
- Tab ที่ชัดเจน
- ใช้งาน ง่ายและรวดเร็ว

### วิธีที่ 3: GUI แบบเดิม (Tkinter Simple)
```bash
python main.py
```
เลือก `2` เมื่อเริ่มต้น

### วิธีที่ 4: Command Line (CLI)
```bash
python main.py
```
เลือก `1` เมื่อเริ่มต้น - ใช้ terminal เพื่อใส่ข้อมูล

### วิธีที่ 5: ใช้ Python Code โดยตรง
```python
from youtube_uploader import YouTubeUploader

uploader = YouTubeUploader('credentials.json')

# อัพโหลดวีดีโอปกติ
uploader.upload_video(
    video_file='video.mp4',
    title='ชื่อวีดีโอ',
    description='คำอธิบาย',
    tags=['tag1', 'tag2'],
    category_id='22',
    privacy_status='unlisted',
    is_short=False
)

# อัพโหลด YouTube Shorts
uploader.upload_video(
    video_file='short.mp4',
    title='Short ของฉัน',
    description='Short description',
    tags=['viral', 'trending'],
    category_id='22',
    privacy_status='public',
    is_short=True  # ← เปลี่ยนเป็น True สำหรับ Shorts
)
```

## 🔧 Category IDs (หมวดหมู่)
- 1: Film & Animation
- 2: Autos & Vehicles
- 10: Music
- 15: Pets & Animals
- 17: Sports
- 18: Short Movies
- 19: Show
- 20: Trailer
- 21: Video clips
- 22: **People** (ค่าเริ่มต้น)
- 23: Comedy
- 24: Entertainment
- 25: News & Politics
- 26: Howto & Style
- 27: Education
- 28: Science & Tech
- 29: Nonprofits & Activism

## Desktop App Features

### PySide6 App
- ✨ Material Design UI
- 📁 Drag & Drop support
- 📊 Real-time progress bar
- 🧵 Background upload (no UI freeze)
- 🎨 Professional appearance
- ⚡ Smooth animations

### Tkinter App
- 📋 Tab-based interface
- 📁 File browser
- 📊 Progress tracking
- 🧵 Background upload
- 📦 No extra dependencies
- 💨 Lightweight & fast

## 🔐 Privacy Status
- `private`: เฉพาะตัวเอง
- `unlisted`: ปกปิด (อนุญาตให้ผู้ที่มีลิงก์ดูได้)
- `public`: สาธารณะ

## 📝 ตัวอย่างไฟล์วีดีโอที่รองรับ
- `.mp4`
- `.avi`
- `.mov`
- `.mkv`
- และอื่นๆ ที่ YouTube รองรับ

## 📱 YouTube Shorts
**ข้อกำหนด:**
- ความยาววีดีโอ: 15-60 วินาที
- สัดส่วน: 9:16 (แนวตั้ง)
- ความละเอียด: 1080x1920 ขึ้นไป
- ตั้งค่า `is_short=True` ตอนอัพโหลด

เมื่อตั้งค่า `is_short=True`:
- จะเพิ่ม tag `#Shorts` โดยอัตโนมัติ
- ปรากฎว่าเป็น Short บน YouTube
- ตรวจสอบให้แน่ใจว่าวีดีโอเป็นแนวตั้งสำหรับผลลัพธ์ที่ดีที่สุด

## ⚠️ หมายเหตุ
- ครั้งแรกที่รันโปรแกรม จะเปิด browser เพื่อให้คุณล็อกอิน Google
- Token จะถูกบันทึกในไฟล์ `token.pickle` สำหรับการใช้งานครั้งต่อไป
- ไม่ต้องล็อกอิน Google ใหม่ทุกครั้ง

## 🐛 แก้ไขปัญหา

### ปัญหา: "ไม่พบไฟล์ credentials.json"
→ ติดตั้งตามขั้นตอนที่ 2 ด้านบน

### ปัญหา: "OAuth error"
→ ลบไฟล์ `token.pickle` แล้วรันใหม่

### ปัญหา: "Invalid video file"
→ ตรวจสอบเส้นทางไฟล์และให้แน่ใจว่าไฟล์มีอยู่
