# 📺 ffprobe Installation & Troubleshooting

## What is ffprobe?

**ffprobe** is a tool that analyzes video files to detect:
- ✅ Video duration (seconds)
- ✅ Resolution (width × height)
- ✅ Aspect ratio
- ✅ Frame rate
- ✅ Codecs

Without ffprobe, the app **cannot automatically validate YouTube Shorts** and must rely on manual checking.

---

## Installation

### 🪟 Windows

**Option 1: Chocolatey (Recommended)**
```powershell
choco install ffmpeg
```

**Option 2: Download & Install**
1. Visit https://ffmpeg.org/download.html
2. Click "Windows builds"
3. Download full build (e.g., "ffmpeg-N-108750-g...")
4. Extract to `C:\ffmpeg`
5. Add to PATH:
   - Right-click "This PC" → Properties
   - Advanced system settings → Environment Variables
   - New: `FFMPEG_PATH` = `C:\ffmpeg\bin`
   - Edit PATH, add `C:\ffmpeg\bin`

**Verify Installation:**
```powershell
ffprobe -version
```

---

### 🍎 macOS

```bash
brew install ffmpeg
```

**Verify:**
```bash
ffprobe -version
```

---

### 🐧 Linux (Ubuntu/Debian)

```bash
sudo apt update
sudo apt install ffmpeg
```

**Verify:**
```bash
ffprobe -version
```

---

### 🐧 Linux (Fedora/RHEL)

```bash
sudo dnf install ffmpeg
```

---

## Troubleshooting

### "ffprobe: command not found"

**Problem:** ffprobe is installed but PATH not updated

**Solution:**
1. **Windows:** Restart computer or reload terminal
2. **macOS/Linux:** Restart terminal or run:
   ```bash
   source ~/.bashrc  # or ~/.zshrc for newer Macs
   ```

---

### "❌ Cannot check resolution/duration"

**Problem:** ffprobe not installed or not in PATH

**What the app does:**
- ✅ Still allows upload
- ⚠️ Shows manual checklist instead
- 📋 User must verify:
  - Duration: 15-60 seconds
  - Aspect ratio: 9:16 (vertical)
  - File size: < 500MB

**Solution:** Install ffmpeg (see above)

---

## YouTube Upload Quota Limits

### Error Message
```
The user has exceeded the number of videos they may upload
uploadLimitExceeded
```

### What This Means

YouTube restricts new accounts to prevent spam:
- **New accounts** (< 1 month): ~100-200 videos per 24 hours
- **Verified accounts**: Higher limits
- **Flagged accounts**: Limited indefinitely

### Solutions

**Option 1: Wait 24 hours**
- Quota resets daily
- Try again tomorrow

**Option 2: Verify Your Account**
1. Go to youtube.com
2. Settings → Channel → Features
3. Verify phone number
4. This increases quota limits

**Option 3: Request Quota Increase**
1. Go to YouTube Help Community
2. Report the issue
3. YouTube team may increase limits

**Option 4: Contact YouTube Support**
- Go to https://support.google.com/youtube
- Select "Upload quota limit"
- Explain your use case

---

## Integration with App

### What the App Does

1. **On Startup:**
   - Checks if ffprobe is available
   - Shows status in console

2. **On Shorts Selection:**
   - If ffprobe available: Auto-validates video
   - If ffprobe missing: Shows manual checklist

3. **Before Upload:**
   - Warns if validation failed
   - Allows user to proceed anyway

### Console Output Examples

**With ffprobe:**
```
✓ ffprobe available - Auto-validation enabled
🔍 ตรวจสอบเกณฑ์ YouTube Shorts...
✓ Shorts ตรงตามเกณฑ์ (1080×1920, 30s)
```

**Without ffprobe:**
```
⚠️ ffprobe not found - Manual validation only
⚠️ ffprobe ยังไม่ติดตั้ง
📺 ffmpeg installation: brew install ffmpeg
```

---

## Optimal Setup

For best experience:

1. ✅ Install ffmpeg (includes ffprobe)
2. ✅ Verify installation: `ffprobe -version`
3. ✅ Restart the app
4. ✅ When selecting Shorts, auto-validation will run

---

## Technical Details

### ffprobe Command Used

```bash
ffprobe -v error -show_entries format=duration:stream=width,height \
        -of json video.mp4
```

This outputs JSON like:
```json
{
  "streams": [
    {
      "width": 1080,
      "height": 1920
    }
  ],
  "format": {
    "duration": "30.5"
  }
}
```

### Aspect Ratio Calculation

```
aspect_ratio = width / height
For 9:16: aspect_ratio = 9/16 = 0.5625
Tolerance: ±0.1 (range: 0.4625 to 0.6625)
```

**Examples:**
- ✅ 1080×1920: 1080/1920 = 0.5625 (9:16 perfect)
- ✅ 540×960: 540/960 = 0.5625 (9:16 perfect)
- ❌ 1920×1080: 1920/1080 = 1.778 (landscape, not vertical)
- ❌ 800×1600: 800/1600 = 0.5 (too wide)

---

## FAQ

**Q: Is ffprobe required?**
A: No, but it enables automatic validation. Without it, you must manually check.

**Q: Does it slow down the app?**
A: ffprobe check takes ~0.5-2 seconds per video.

**Q: Can I use a different tool?**
A: The app specifically uses ffprobe. Other tools would require code changes.

**Q: Is it safe?**
A: Yes, ffmpeg/ffprobe is open-source and widely used.

**Q: Will it work offline?**
A: Yes, ffprobe is fully local and doesn't need internet.

**Q: How do I uninstall ffmpeg?**
A: `choco uninstall ffmpeg` (Windows) or `brew uninstall ffmpeg` (macOS)

---

## Getting Help

If installation fails:

1. **Check Installation:**
   ```bash
   ffprobe -version
   ```

2. **Check PATH:**
   ```bash
   which ffprobe    # macOS/Linux
   where ffprobe    # Windows
   ```

3. **Reinstall:**
   - Remove current installation
   - Install fresh from official source

4. **Ask for Help:**
   - Run app and share console output
   - Check error message details
   - Try manual validation in the meantime

---

**Last Updated:** December 27, 2025
**Status:** Complete Guide
