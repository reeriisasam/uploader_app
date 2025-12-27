# YouTube & TikTok Uploader - Modern UI Guide

## ✨ New Features (Modern Sidebar UI)

Your uploader now supports **dual-platform uploads**:
- **YouTube Shorts**: Full support with validation
- **TikTok**: Auto-upload when selecting Shorts

---

## 🚀 How to Launch

### Option 1: Modern UI (Recommended) 
```bash
python main.py
# Then select: 4 (Modern Sidebar - YouTube + TikTok)
```

### Option 2: Classic PySide6 UI
```bash
python main.py
# Then select: 2 (GUI แบบเดิม)
```

### Option 3: Tkinter UI (Lightweight)
```bash
python main.py
# Then select: 3 (GUI แบบ Tkinter)
```

### Option 4: CLI Mode
```bash
python main.py
# Then select: 1 (CLI)
```

---

## 📱 Modern UI Features

### Sidebar Navigation
- 📤 **Upload**: Upload videos to YouTube & TikTok
- 📊 **History**: View past uploads
- ⚙️ **Settings**: Manage authentication

### Upload Flow

#### 1️⃣ Select Video File
- Drag & drop video into zone OR
- Click "Browse Files" button
- Supports: MP4, MOV, AVI, MKV

#### 2️⃣ Choose Video Type
- 📱 **YouTube Shorts (& TikTok)**: 15-60 seconds, vertical 9:16
  - Auto-uploads to BOTH platforms
  - Adds `#Shorts` tag to YouTube
- 📺 **Normal Video**: Any duration/resolution
  - YouTube only

#### 3️⃣ Enter Video Details
- **Title**: Video name (max 100 chars)
- **Description**: Optional details
- **Tags**: Comma-separated (e.g., `music,dance,trending`)
- **Privacy**: Private / Unlisted / Public

#### 4️⃣ Review & Upload
- Check platform requirements
- Click "🚀 Upload to YouTube & TikTok"
- Monitor progress bar

#### 5️⃣ Track Results
- Real-time upload status
- View in History tab
- Check console for error messages

---

## 🎯 Shorts Upload Process

### When You Select "📱 YouTube Shorts (& TikTok)"

**Step 1: Validation**
```
🔍 Checking Shorts requirements...
✓ Duration: 15-60 seconds
✓ Aspect ratio: 9:16 (vertical)
✓ File size: < 500MB
```

**Step 2: Confirmation Dialog**
```
"This will upload to:
✅ YouTube Shorts
✅ TikTok

Continue?"
```

**Step 3: Upload**
```
20%: Uploading to YouTube...
50%: ✅ YouTube upload successful
60%: Uploading to TikTok...
100%: ✅ TikTok upload successful!
```

**Result:**
- Video appears in YouTube Shorts feed
- Video appears in TikTok trending feed
- Both have same title, description, tags

---

## 🔐 Authentication Setup

### YouTube (Already Configured)
1. You already have `credentials.json`
2. First upload will open login browser
3. Follow login prompts
4. Token saved automatically
5. Future uploads use saved token

### TikTok (New Setup)

#### Option A: Using API (Recommended)

1. Visit: https://www.tiktok.com/developer/apps
2. Click "Create an app"
3. Fill in app details:
   - **App name**: "My Video Uploader"
   - **App purpose**: "Upload videos to TikTok"
4. Wait for approval
5. Get **Access Token**
6. Create `tiktok_credentials.json`:
```json
{
  "access_token": "your_access_token_here",
  "user_id": "your_user_id_here"
}
```
7. Save in same folder as main.py

#### Option B: Manual Upload
1. If TikTok not authenticated, app still uploads to YouTube
2. You can manually upload to TikTok via web/app
3. Keep title & description same for consistency

---

## 📊 Settings Tab

### YouTube Settings
- 🔑 **Re-authenticate YouTube**: Login with different account
- Current status: Shows if authenticated

### TikTok Settings
- 🔑 **Setup TikTok Authentication**: Configure API credentials
- 🚪 **Logout TikTok**: Clear saved credentials

### Master Controls
- 🚪 **Logout** (sidebar): Clear all authentication
  - Requires re-login next upload
  - Safe if sharing device

---

## ✅ Validation Requirements

### YouTube Shorts
| Requirement | Value |
|-------------|-------|
| Duration | 15-60 seconds |
| Aspect Ratio | 9:16 (vertical) |
| Resolution | 1080×1920 or 720×1280 |
| File Size | < 500MB |
| Format | MP4, MOV, etc. |

### TikTok Shorts
| Requirement | Value |
|-------------|-------|
| Duration | 15-60 seconds (21-60 recommended) |
| Aspect Ratio | 9:16 (vertical) |
| Resolution | 1080×1920 recommended |
| File Size | < 287.6MB |
| Format | MP4, H.264/H.265 |

---

## 🔧 Troubleshooting

### "YouTube: Not authenticated"
**Solution:**
1. Go to Settings tab
2. Click "Re-authenticate YouTube"
3. Follow browser login
4. Try upload again

### "TikTok: Not authenticated"
**Solutions:**
1. Check if `tiktok_credentials.json` exists
2. Go to Settings → "Setup TikTok Authentication"
3. Follow instructions to get access token
4. Save credentials file

### Upload fails with "uploadLimitExceeded"
**Issue:** YouTube account has reached daily upload limit
**Solution:**
1. Wait 24 hours
2. Or verify account at https://www.youtube.com/verify
3. Contact YouTube support if limit is too low

### "Cannot verify video properties" Warning
**Issue:** ffprobe not installed
**Solution:**
```bash
# Windows (with Chocolatey)
choco install ffmpeg

# Or download from https://ffmpeg.org/download.html

# Linux
sudo apt install ffmpeg

# Mac (with Homebrew)
brew install ffmpeg
```

### Video uploads but appears in wrong section
**Issue:** Video duration/aspect ratio not meeting platform specs
**Solution:**
1. Check actual video properties (e.g., with VLC player)
2. If not vertical 9:16, select "📺 Normal Video" instead
3. If > 60 seconds, select "📺 Normal Video" instead

---

## 📁 New Files Created

| File | Purpose |
|------|---------|
| `tiktok_uploader.py` | TikTok API integration |
| `uploader_app_modern.py` | Modern sidebar UI |
| `tiktok_credentials.json` | TikTok API token (auto-created) |

---

## 🎨 UI Components

### Modern Design Features
- ✨ **Sidebar Navigation**: Easy access to all features
- 🎯 **Drag-Drop Support**: Quick file selection
- 📊 **Real-time Progress**: Watch upload status
- 🎨 **Modern Styling**: Clean, professional appearance
- 📱 **Responsive Layout**: Works on different screen sizes

### Color Scheme
- Primary Blue: `#007bff` (actions, highlights)
- Success Green: `#28a745` (upload button)
- Danger Red: `#dc3545` (logout button)
- Neutral Gray: `#f8f9fa`, `#e0e0e0` (backgrounds)

---

## 💡 Pro Tips

### Optimize for Both Platforms
1. **Title**: Keep it catchy and relevant
   - YouTube max: 100 chars
   - TikTok max: 150 chars (safe)
2. **Description**: 
   - YouTube: Full description helpful
   - TikTok: Limited to caption, keep concise
3. **Tags**: Use trending hashtags
   - YouTube: Separate with commas
   - TikTok: Include # symbol

### Best Practices
- ✅ Upload during peak hours
- ✅ Use trending sounds/music (if applicable)
- ✅ Test aspect ratio before uploading
- ✅ Keep title consistent across platforms
- ❌ Don't upload same content too frequently
- ❌ Don't use misleading thumbnails/titles

### Batch Uploads
1. Prepare multiple videos
2. Use History tab to track uploads
3. Upload one at a time (wait for completion)
4. Monitor performance on each platform

---

## 📞 Support & Issues

### Common Questions

**Q: Can I upload to TikTok without YouTube?**
A: No - current version uploads to both. Select normal video to skip YouTube, but TikTok still requires API setup.

**Q: What if TikTok authentication fails?**
A: The app still uploads to YouTube. You can manually upload to TikTok via TikTok app or web.

**Q: Can I change video type after selecting?**
A: Yes - select different radio button at any time. Progress bar will reset.

**Q: Will tokens expire?**
A: YouTube token auto-refreshes. TikTok token lasts 30 days (check TikTok app settings to extend).

---

## 🚀 Next Steps

1. **Install dependencies** (if not already done):
   ```bash
   pip install PySide6 google-auth-oauthlib google-api-python-client
   ```

2. **Optional - Install ffprobe for validation**:
   ```bash
   # Windows: download from ffmpeg.org
   # Linux: sudo apt install ffmpeg
   # Mac: brew install ffmpeg
   ```

3. **Launch the app**:
   ```bash
   python main.py
   # Select: 4 (Modern Sidebar UI)
   ```

4. **Authenticate**:
   - YouTube: Click upload, follow browser login
   - TikTok: Settings → Setup Authentication

5. **Start uploading**!

---

## 📚 Related Documentation

- [YOUTUBE_SHORTS_EXPLANATION.md](YOUTUBE_SHORTS_EXPLANATION.md) - Shorts technical details
- [UPLOAD_ROUTING_VERIFICATION.md](UPLOAD_ROUTING_VERIFICATION.md) - Upload flow documentation
- [README.md](README.md) - Project overview

---

**Version**: 2.0 (Modern UI Update)  
**Last Updated**: December 27, 2025  
**Status**: Production Ready ✅
