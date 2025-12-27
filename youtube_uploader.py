import os
import pickle
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_httplib2 import AuthorizedHttp
import googleapiclient.discovery
import googleapiclient.errors

# Try to import ffprobe for video validation
try:
    import subprocess
    import json
    HAS_FFPROBE = True
except:
    HAS_FFPROBE = False

# Check if ffprobe is actually available
def check_ffprobe_available():
    """Check if ffprobe executable exists"""
    if not HAS_FFPROBE:
        return False
    try:
        result = subprocess.run(['ffprobe', '-version'], 
                              capture_output=True, timeout=5)
        return result.returncode == 0
    except:
        return False

HAS_FFPROBE = check_ffprobe_available()

# YouTube API scope
SCOPES = ['https://www.googleapis.com/auth/youtube.upload']

class YouTubeUploader:
    def __init__(self, credentials_file='credentials.json'):
        self.credentials_file = credentials_file
        self.youtube = None
        self.authenticated = False
        self.authenticate()
    
    def validate_shorts_requirements(self, video_file):
        """
        ตรวจสอบว่า video ตรงตามเกณฑ์ YouTube Shorts
        - ระยะเวลา: 15-60 วินาที
        - Aspect ratio: Vertical (9:16)
        - ขนาด: < 500MB
        
        Returns: (is_valid, message, properties_dict)
            - is_valid: True=ตรงตาม, False=ไม่ตรงตาม, None=ไม่สามารถตรวจสอบได้
            - message: รายละเอียด
            - properties_dict: ข้อมูล resolution, duration, etc.
        """
        try:
            properties = {}
            
            # ตรวจสอบขนาดไฟล์ก่อน
            file_size_mb = os.path.getsize(video_file) / (1024 * 1024)
            properties['file_size_mb'] = file_size_mb
            
            if file_size_mb > 500:
                return False, f"❌ ไฟล์ใหญ่เกินไป ({file_size_mb:.1f}MB > 500MB)", properties
            
            # ถ้ามี ffprobe ให้ใช้ตรวจสอบ resolution และ duration
            if HAS_FFPROBE:
                try:
                    result = subprocess.run(
                        ['ffprobe', '-v', 'error', '-show_entries',
                         'format=duration:stream=width,height',
                         '-of', 'json', video_file],
                        capture_output=True, text=True, timeout=10
                    )
                    if result.returncode == 0:
                        data = json.loads(result.stdout)
                        
                        # ตรวจสอบระยะเวลา
                        if 'format' in data and 'duration' in data['format']:
                            duration = float(data['format']['duration'])
                            properties['duration'] = duration
                            if duration < 15 or duration > 60:
                                return False, f"❌ ความยาว {int(duration)} วินาที (ต้อง 15-60)", properties
                        
                        # ตรวจสอบ aspect ratio (STRICT: ต้องเป็น 9:16)
                        if 'streams' in data and len(data['streams']) > 0:
                            stream = data['streams'][0]
                            if 'width' in stream and 'height' in stream:
                                width = stream['width']
                                height = stream['height']
                                properties['width'] = width
                                properties['height'] = height
                                
                                aspect_ratio = width / height if height > 0 else 0
                                properties['aspect_ratio'] = aspect_ratio
                                
                                # Shorts ต้องเป็น vertical (9:16 = 0.5625)
                                # Allow tolerance: ±0.1
                                target_ratio = 9 / 16  # 0.5625
                                tolerance = 0.1
                                
                                if aspect_ratio < (target_ratio - tolerance):
                                    return False, f"❌ ความกว้างมากเกินไป\n{width}×{height} (ratio {aspect_ratio:.2f})\nต้องเป็น 9:16 (0.56)", properties
                                elif aspect_ratio > (target_ratio + tolerance):
                                    return False, f"❌ ความสูงมากเกินไป\n{width}×{height} (ratio {aspect_ratio:.2f})\nต้องเป็น 9:16 (0.56)", properties
                        
                        return True, f"✓ Shorts ตรงตามเกณฑ์\n({width}×{height}, {int(duration)}s)", properties
                except:
                    pass  # ffprobe not available
            
            # ถ้า ffprobe ไม่ได้ติดตั้ง แต่ขนาดไฟล์ OK
            ffprobe_install = (
                "📺 ffprobe ยังไม่ติดตั้ง (ทำให้ไม่สามารถตรวจสอบ resolution/duration)\n"
                "ถ้าต้องการตรวจสอบอัตโนมัติ ติดตั้ง ffmpeg ได้ที่:\n"
                "• Windows: choco install ffmpeg\n"
                "• macOS: brew install ffmpeg\n"
                "• Linux: sudo apt install ffmpeg\n\n"
                "⚠️  ตรวจสอบด้วยตนเอง:\n"
                "✓ ระยะเวลา: 15-60 วินาที\n"
                "✓ สัดส่วน: 9:16 (vertical)\n"
                "✓ ขนาด: < 500MB"
            )
            return None, ffprobe_install, properties
        
        except Exception as e:
            return None, f"⚠️  ไม่สามารถตรวจสอบ: {str(e)}", {}
    
    def authenticate(self):
        """ตรวจสอบสิทธิ์และสร้างการเชื่อมต่อ YouTube"""
        try:
            creds = None
            
            # โหลด token ที่เก็บไว้
            if os.path.exists('token.pickle'):
                with open('token.pickle', 'rb') as token:
                    creds = pickle.load(token)
            
            # หากไม่มี token หรือหมดอายุ ให้สร้างใหม่
            if not creds or not creds.valid:
                if creds and creds.expired and creds.refresh_token:
                    creds.refresh(Request())
                else:
                    flow = InstalledAppFlow.from_client_secrets_file(
                        self.credentials_file, SCOPES)
                    creds = flow.run_local_server(port=0)
                
                # บันทึก token สำหรับการใช้งานครั้งต่อไป
                with open('token.pickle', 'wb') as token:
                    pickle.dump(creds, token)
            
            self.youtube = googleapiclient.discovery.build(
                'youtube', 'v3', credentials=creds)
            self.authenticated = True
            print("✓ ตรวจสอบสิทธิ์สำเร็จ")
        except Exception as e:
            print(f"✗ ไม่สามารถเข้าสู่ระบบ: {e}")
            self.authenticated = False
    
    def logout(self) -> bool:
        """ออกจากระบบและลบ token"""
        try:
            if os.path.exists('token.pickle'):
                os.remove('token.pickle')
            self.authenticated = False
            self.youtube = None
            print("✓ ออกจากระบบสำเร็จ")
            return True
        except Exception as e:
            print(f"✗ ไม่สามารถออกจากระบบ: {e}")
            return False
    
    def upload_video(self, video_file, title, description="", tags=[], category_id="22", privacy_status='unlisted', is_short=False):
        """
        อัพโหลดวีดีโอไปยัง YouTube
        
        Parameters:
        - video_file: เส้นทางไฟล์วีดีโอ (เช่น 'video.mp4')
        - title: ชื่อวีดีโอ
        - description: คำอธิบายวีดีโอ (optional)
        - tags: เทก (optional)
        - category_id: หมวดหมู่วีดีโอ (default: 22 = People)
        - privacy_status: ความเป็นส่วนตัว (private, unlisted, public)
        - is_short: อัพโหลดเป็น YouTube Shorts (True/False)
        """
        
        if not os.path.exists(video_file):
            print(f"✗ ไม่พบไฟล์: {video_file}")
            return None
        
        # ตรวจสอบเกณฑ์ Shorts ถ้าเป็น Shorts
        if is_short:
            print("🔍 ตรวจสอบเกณฑ์ YouTube Shorts...")
            is_valid, message, properties = self.validate_shorts_requirements(video_file)
            print(message)
            if is_valid is False:  # False = validation failed, None = warning only
                print("✗ ไฟล์ไม่ตรงตามเกณฑ์ Shorts - ยังคงพยายามอัพโหลด (YouTube จะตรวจสอบ)")
        
        try:
            short_label = "📱 Short" if is_short else "📤"
            print(f"{short_label} กำลังอัพโหลด: {title}")
            
            body = {
                'snippet': {
                    'title': title,
                    'description': description,
                    'tags': tags + ['#Shorts'] if is_short else tags,
                    'categoryId': category_id
                },
                'status': {
                    'privacyStatus': privacy_status  # unlisted, private, public
                }
            }
            
            # เตรียมไฟล์วีดีโอ
            insert_request = self.youtube.videos().insert(
                part='snippet,status',
                body=body,
                media_body=googleapiclient.http.MediaFileUpload(
                    video_file,
                    chunksize=-1,
                    resumable=True
                )
            )
            
            # ดำเนินการอัพโหลด
            response = None
            while response is None:
                status, response = insert_request.next_chunk()
                if status:
                    print(f"  ความคืบหน้า: {int(status.progress() * 100)}%")
            
            video_id = response['id']
            print(f"✓ อัพโหลดสำเร็จ!")
            print(f"  ID วีดีโอ: {video_id}")
            print(f"  ลิงก์: https://youtu.be/{video_id}")
            
            return video_id
            
        except googleapiclient.errors.HttpError as e:
            print(f"✗ เกิดข้อผิดพลาด: {e}")
            return None


if __name__ == '__main__':
    # สร้าง uploader
    uploader = YouTubeUploader()
    
    # ตัวอย่างการใช้งาน
    uploader.upload_video(
        video_file='video.mp4',
        title='วีดีโอของฉัน',
        description='นี่คือคำอธิบายวีดีโอ',
        tags=['test', 'youtube', 'python'],
        category_id='22'
    )
