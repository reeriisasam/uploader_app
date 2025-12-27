# 🚀 YouTube Uploader - Quick Reference

## Installation (One-time Setup)

```bash
# 1. Install base dependencies
pip install -r requirements.txt

# 2. Install desktop app dependencies (optional)
pip install -r requirements_desktop.txt

# 3. Create YouTube API credentials
# Visit: https://console.cloud.google.com
# - Create project
# - Enable YouTube Data API v3
# - Create OAuth 2.0 Client ID (Desktop)
# - Download as JSON → rename to credentials.json
```

## Running the App

| App | Command | Best For |
|-----|---------|----------|
| **PySide6** ⭐ | `python uploader_app.py` | Modern UI, production |
| **Tkinter** | `python uploader_app_tkinter.py` | Lightweight, no deps |
| **Original GUI** | `python main.py` (choose 2) | Basic usage |
| **CLI** | `python main.py` (choose 1) | Scripting/automation |

## Video Upload Checklist

- [ ] Select video file (MP4, MOV, AVI, MKV)
- [ ] Enter video title (required)
- [ ] Add description (optional)
- [ ] Add tags (optional, comma-separated)
- [ ] Choose video type:
  - [ ] Normal (any resolution/length)
  - [ ] Shorts (15-60 sec, vertical 9:16)
- [ ] Set privacy level:
  - [ ] Private (only you)
  - [ ] Unlisted (link only)
  - [ ] Public (anyone)
- [ ] Click Upload
- [ ] Wait for completion
- [ ] Copy video ID from success message

## YouTube Shorts Requirements

```
Duration:    15-60 seconds
Resolution:  1080×1920 (vertical)
Aspect:      9:16
Format:      MP4, MOV, M4V
File size:   < 500MB
```

## Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| Ctrl+R | Reset form |
| Ctrl+U | Start upload |
| Ctrl+Q | Quit |
| Ctrl+O | Open file browser |

## File Locations

```
credentials.json   ← YouTube OAuth (you must create)
token.pickle       ← OAuth token cache (auto-created)
uploader_app.py    ← PySide6 desktop app
uploader_app_tkinter.py ← Tkinter desktop app
main.py            ← Original CLI/GUI
youtube_uploader.py ← Core YouTube API wrapper
```

## Troubleshooting

| Problem | Solution |
|---------|----------|
| "No module named 'PySide6'" | `pip install PySide6` |
| "credentials.json not found" | Create OAuth credentials (see above) |
| "Authentication failed" | Delete `token.pickle` and try again |
| "Invalid video format" | Use MP4, MOV, AVI, or MKV |
| "Upload fails silently" | Check console for error details |
| "UI is slow" | Upload runs in background - be patient |

## API Reference (Python)

### Upload Video
```python
from youtube_uploader import YouTubeUploader

uploader = YouTubeUploader('credentials.json')

video_id = uploader.upload_video(
    video_file='path/to/video.mp4',
    title='My Video Title',
    description='Optional description',
    tags=['tag1', 'tag2'],
    category_id='22',  # 22 = People
    privacy_status='unlisted',  # private/unlisted/public
    is_short=False  # True for Shorts
)

print(f"Uploaded! Watch at: https://youtu.be/{video_id}")
```

### Category IDs
```
1: Film & Animation
2: Autos & Vehicles
10: Music
15: Pets & Animals
17: Sports
22: People (default)
23: Comedy
24: Entertainment
25: News & Politics
26: Howto & Style
27: Education
28: Science & Tech
29: Nonprofits & Activism
```

## Performance Tips

✅ **DO:**
- Use Shorts for 15-60 second videos
- Set appropriate tags for discoverability
- Start with "Unlisted" for testing
- Check video quality before uploading
- Use vertical format (9:16) for Shorts

❌ **DON'T:**
- Upload same video twice
- Ignore error messages
- Use too many tags (10+ is overkill)
- Interrupt upload process
- Upload copyrighted content

## Security Reminders

🔐 **Protect:**
- Keep `credentials.json` private
- Don't share `token.pickle`
- Don't commit credentials to git
- Use environment variables for secrets

## Getting Help

1. Check **README.md** for usage guide
2. Check **DESKTOP_APP_GUIDE.md** for detailed help
3. Check **APPS_COMPARISON.md** for feature comparison
4. Review console output for error details
5. Check YouTube API documentation

## Useful Links

- [YouTube Data API Docs](https://developers.google.com/youtube/v3)
- [Google Cloud Console](https://console.cloud.google.com)
- [OAuth 2.0 Guide](https://developers.google.com/identity/protocols/oauth2)
- [PySide6 Docs](https://doc.qt.io/qtforpython/)

## Version Info

```
Python:       3.8+
PySide6:      6.5.0+
Tkinter:      Built-in (3.8+)
Google APIs:  2.80.0+
```

## Quick Command Reference

```bash
# Check Python version
python --version

# Install packages
pip install -r requirements.txt
pip install -r requirements_desktop.txt

# Check syntax
python -m py_compile uploader_app.py

# List installed packages
pip list

# Upgrade pip
python -m pip install --upgrade pip

# Run PySide6 app
python uploader_app.py

# Run Tkinter app
python uploader_app_tkinter.py

# Run CLI
python main.py

# Remove token to force re-authentication
rm token.pickle  # or del token.pickle on Windows
```

---

**💡 Pro Tip:** Start with the PySide6 app for best experience!

**🆘 Need help?** See **README.md** or **DESKTOP_APP_GUIDE.md**

---

Last updated: December 27, 2025
