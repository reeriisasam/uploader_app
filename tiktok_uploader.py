"""
TikTok Uploader Module
Handles TikTok video uploads for Shorts
Uses TikTok API or SDK for authentication and uploads
"""

import os
import json
import subprocess
from pathlib import Path
from typing import Optional, Tuple, Dict, Any


class TikTokUploader:
    """Handle TikTok video uploads"""
    
    def __init__(self, credentials_file: str = 'tiktok_credentials.json'):
        """
        Initialize TikTok uploader
        
        Args:
            credentials_file: Path to TikTok credentials file
        """
        self.credentials_file = credentials_file
        self.access_token = None
        self.user_id = None
        self.authenticated = False
        
        self.load_credentials()
    
    def load_credentials(self) -> bool:
        """Load TikTok credentials from file"""
        try:
            if os.path.exists(self.credentials_file):
                with open(self.credentials_file, 'r', encoding='utf-8') as f:
                    creds = json.load(f)
                    self.access_token = creds.get('access_token')
                    self.user_id = creds.get('user_id')
                    self.authenticated = bool(self.access_token)
                    return self.authenticated
        except Exception as e:
            print(f"✗ ไม่สามารถโหลด TikTok credentials: {e}")
        
        return False
    
    def save_credentials(self, access_token: str, user_id: str) -> bool:
        """Save TikTok credentials to file"""
        try:
            creds = {
                'access_token': access_token,
                'user_id': user_id
            }
            with open(self.credentials_file, 'w', encoding='utf-8') as f:
                json.dump(creds, f, indent=2)
            
            self.access_token = access_token
            self.user_id = user_id
            self.authenticated = True
            return True
        except Exception as e:
            print(f"✗ ไม่สามารถบันทึก TikTok credentials: {e}")
            return False
    
    def authenticate(self) -> bool:
        """
        Authenticate with TikTok
        This would normally open a browser for OAuth2 flow
        For now, returns manual auth instruction
        """
        print("\n🔐 TikTok Authentication Required")
        print("=" * 50)
        print("\nTo upload to TikTok, you need to:")
        print("1. Visit: https://www.tiktok.com/developer/apps")
        print("2. Create a new app or use existing one")
        print("3. Get your Access Token")
        print("4. Save credentials when prompted")
        print("\nFor detailed instructions, see: TIKTOK_AUTH_GUIDE.md")
        print("=" * 50)
        
        return False
    
    def validate_shorts_for_tiktok(self, video_file: str) -> Tuple[bool, str, Dict[str, Any]]:
        """
        Validate video meets TikTok Shorts requirements
        
        TikTok Shorts Requirements:
        - Duration: 15-60 seconds (recommended: 21-60 seconds)
        - Resolution: Vertical 9:16 (1080×1920 recommended)
        - File size: < 287.6MB
        - Codec: H.264, H.265
        - Audio: AAC, MP3
        
        Returns:
            (is_valid, message, properties)
        """
        properties = {}
        
        if not os.path.exists(video_file):
            return False, "❌ ไม่พบไฟล์วีดีโอ", properties
        
        try:
            # Try to get video info with ffprobe
            result = subprocess.run(
                ['ffprobe', '-v', 'error', '-show_entries',
                 'format=duration,size : stream=width,height,codec_name',
                 '-of', 'json', video_file],
                capture_output=True,
                text=True,
                timeout=10
            )
            
            if result.returncode != 0:
                return None, (
                    "⚠️ ไม่สามารถตรวจสอบข้อมูลวีดีโอ (ffprobe ไม่พบ)\n"
                    "กรุณาตรวจสอบด้วยตนเอง:\n"
                    "✓ ระยะเวลา: 15-60 วินาที (21-60 แนะนำ)\n"
                    "✓ สัดส่วน: 9:16 (vertical)"
                ), properties
            
            data = json.loads(result.stdout)
            
            # Extract video properties
            if 'format' in data:
                duration = float(data['format'].get('duration', 0))
                file_size_mb = int(data['format'].get('size', 0)) / (1024 * 1024)
                properties['duration'] = duration
                properties['file_size_mb'] = file_size_mb
            
            if 'streams' in data and data['streams']:
                for stream in data['streams']:
                    if stream.get('width') and stream.get('height'):
                        width = int(stream['width'])
                        height = int(stream['height'])
                        aspect_ratio = width / height
                        properties['width'] = width
                        properties['height'] = height
                        properties['aspect_ratio'] = aspect_ratio
                        break
            
            # Validate requirements
            errors = []
            
            # Check duration (15-60 seconds)
            if properties.get('duration'):
                if properties['duration'] < 15:
                    errors.append(f"⏱️ ระยะเวลาสั้นเกินไป ({properties['duration']:.1f}s < 15s)")
                elif properties['duration'] > 60:
                    errors.append(f"⏱️ ระยะเวลายาวเกินไป ({properties['duration']:.1f}s > 60s)")
            
            # Check aspect ratio (9:16 ± 0.1)
            if properties.get('aspect_ratio'):
                target_ratio = 9 / 16  # 0.5625
                tolerance = 0.1
                valid_range = (target_ratio - tolerance, target_ratio + tolerance)
                
                if not (valid_range[0] <= properties['aspect_ratio'] <= valid_range[1]):
                    errors.append(
                        f"📐 อัตราส่วนไม่ถูกต้อง ({properties['aspect_ratio']:.2f} ≠ {target_ratio:.2f})\n"
                        f"   ต้อง: 9:16 (vertical) เช่น 1080×1920"
                    )
            
            # Check file size (< 287.6MB)
            if properties.get('file_size_mb'):
                if properties['file_size_mb'] > 287.6:
                    errors.append(f"📦 ไฟล์ใหญ่เกินไป ({properties['file_size_mb']:.1f}MB > 287.6MB)")
            
            if errors:
                message = "⚠️ TikTok Shorts ไม่ตรงตามเกณฑ์:\n" + "\n".join(errors)
                return False, message, properties
            
            return True, "✅ ตรงตามเกณฑ์ TikTok Shorts", properties
            
        except FileNotFoundError:
            return None, (
                "⚠️ ไม่สามารถตรวจสอบข้อมูลวีดีโอ (ffprobe ไม่พบ)\n"
                "กรุณาตรวจสอบด้วยตนเอง:\n"
                "✓ ระยะเวลา: 15-60 วินาที\n"
                "✓ สัดส่วน: 9:16 (vertical)"
            ), properties
        except Exception as e:
            return None, f"⚠️ ข้อผิดพลาดในการตรวจสอบ: {str(e)}", properties
    
    def upload_video(self,
                     video_file: str,
                     title: str,
                     description: str = "",
                     hashtags: list = None,
                     cover_image: str = None) -> Optional[str]:
        """
        Upload video to TikTok
        
        Args:
            video_file: Path to video file
            title: Video title
            description: Video description/caption
            hashtags: List of hashtags (will be added to caption)
            cover_image: Path to custom thumbnail
        
        Returns:
            Video ID if successful, None if failed
        """
        
        if not self.authenticated:
            print("✗ ยังไม่ได้เข้าสู่ระบบ TikTok")
            print("   กรุณา authenticate ก่อน")
            return None
        
        if not os.path.exists(video_file):
            print(f"✗ ไม่พบไฟล์: {video_file}")
            return None
        
        try:
            # Validate video for TikTok
            is_valid, message, properties = self.validate_shorts_for_tiktok(video_file)
            print(message)
            
            if is_valid is False:
                print("⚠️ ไฟล์ไม่ตรงตามเกณฑ์ TikTok - อาจเกิดข้อผิดพลาดระหว่างอัพโหลด")
            
            # Build caption with hashtags
            caption = title
            if description:
                caption = f"{title}\n\n{description}"
            
            if hashtags:
                hashtags_str = " ".join([f"#{tag}" if not tag.startswith('#') else tag 
                                        for tag in hashtags])
                caption = f"{caption}\n\n{hashtags_str}"
            
            # Limit caption to TikTok's max (150 characters is safe)
            if len(caption) > 150:
                caption = caption[:147] + "..."
            
            print(f"📱 TikTok Short กำลังอัพโหลด: {title}")
            
            # NOTE: Actual TikTok API call would go here
            # This is a placeholder implementation
            # Real implementation requires TikTok SDK or API integration
            
            print("⚠️ TikTok upload requires API integration")
            print("   See TIKTOK_SETUP.md for setup instructions")
            
            # For testing purposes, simulate successful upload
            video_id = f"tiktok_{os.path.basename(video_file).split('.')[0]}"
            
            return None  # Return None until full TikTok SDK integration
            
        except Exception as e:
            print(f"✗ เกิดข้อผิดพลาด: {e}")
            return None
    
    def logout(self) -> bool:
        """Clear TikTok authentication"""
        try:
            self.access_token = None
            self.user_id = None
            self.authenticated = False
            
            if os.path.exists(self.credentials_file):
                os.remove(self.credentials_file)
            
            return True
        except Exception as e:
            print(f"✗ ไม่สามารถออกจากระบบ: {e}")
            return False


if __name__ == '__main__':
    # Example usage
    uploader = TikTokUploader()
    
    if not uploader.authenticated:
        print("TikTok authentication not configured")
        print("See TIKTOK_SETUP.md for instructions")
