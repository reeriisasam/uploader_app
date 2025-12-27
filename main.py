import os
import sys
from youtube_uploader import YouTubeUploader
try:
    import ui
except Exception:
    ui = None

def main():
    """โปรแกรมอัพโหลดวีดีโอแบบง่าย"""
    
    print("=" * 50)
    print("📱 โปรแกรมอัพโหลดวีดีโอ YouTube")
    print("=" * 50)
    
    # ตรวจสอบไฟล์ credentials.json
    if not os.path.exists('credentials.json'):
        print("\n⚠️  ไม่พบไฟล์ credentials.json")
        print("ขั้นตอน:")
        print("1. ไปที่ https://console.cloud.google.com")
        print("2. สร้าง Project ใหม่")
        print("3. เปิด YouTube Data API v3")
        print("4. สร้าง OAuth 2.0 Client ID (Desktop application)")
        print("5. ดาวน์โหลดเป็น JSON และเปลี่ยนชื่อเป็น credentials.json")
        print("6. วางไฟล์ในโฟลเดอร์นี้")
        return
    
    # สร้าง uploader
    try:
        uploader = YouTubeUploader('credentials.json')
    except Exception as e:
        print(f"✗ ข้อผิดพลาดในการตรวจสอบสิทธิ์: {e}")
        return
    
    print("\n📝 กรุณาใส่ข้อมูลวีดีโอ:")
    print("-" * 50)
    
    # รับข้อมูลจากผู้ใช้
    video_file = input("ชื่อไฟล์วีดีโอ (เช่น video.mp4): ").strip()
    title = input("ชื่อวีดีโอ: ").strip()
    description = input("คำอธิบาย (optional): ").strip()
    tags_input = input("เทก คั่นด้วยจุลภาค (optional): ").strip()
    
    tags = [tag.strip() for tag in tags_input.split(',')] if tags_input else []
    
    # เลือก privacy status
    print("\nเลือกความเป็นส่วนตัว:")
    print("1. Private (ส่วนตัว)")
    print("2. Unlisted (ปกปิด)")
    print("3. Public (สาธารณะ)")
    privacy_choice = input("เลือก (1-3): ").strip()
    
    privacy_map = {'1': 'private', '2': 'unlisted', '3': 'public'}
    privacy_status = privacy_map.get(privacy_choice, 'unlisted')
    
    # เลือก Shorts หรือไม่
    shorts_choice = input("\nอัพโหลดเป็น YouTube Shorts? (y/n, default n): ").strip().lower()
    is_short = shorts_choice == 'y'
    
    # อัพโหลด
    print("\n" + "=" * 50)
    uploader.upload_video(
        video_file=video_file,
        title=title,
        description=description,
        tags=tags,
        category_id='22',
        privacy_status=privacy_status,
        is_short=is_short
    )
    print("=" * 50)

if __name__ == '__main__':
    print('เลือกโหมด:')
    print('1) CLI (เดิม)')
    print('2) GUI แบบเดิม (PySide6)')
    print('3) GUI แบบ Tkinter')
    print('4) GUI แบบใหม่ (Modern Sidebar - YouTube + TikTok)')
    choice = input('เลือก (1-4, default 4): ').strip() or '4'
    
    if choice == '1':
        main()
    elif choice == '2':
        try:
            from uploader_app import YouTubeUploaderApp
            from PySide6.QtWidgets import QApplication
            app = QApplication(sys.argv)
            window = YouTubeUploaderApp()
            window.show()
            sys.exit(app.exec())
        except Exception as e:
            print(f"✗ ไม่สามารถเปิด GUI: {e}")
            main()
    elif choice == '3':
        try:
            from uploader_app_tkinter import YouTubeUploaderTkApp
            root = YouTubeUploaderTkApp()
            root.mainloop()
        except Exception as e:
            print(f"✗ ไม่สามารถเปิด GUI: {e}")
            main()
    elif choice == '4':
        try:
            from uploader_app_modern import main as modern_main
            modern_main()
        except Exception as e:
            print(f"✗ ไม่สามารถเปิด Modern GUI: {e}")
            print("กรุณาติดตั้ง: pip install PySide6")
            main()
    else:
        if ui:
            ui.run()
        else:
            print('ไม่พบโมดูล UI, เรียก CLI แทน')
            main()
