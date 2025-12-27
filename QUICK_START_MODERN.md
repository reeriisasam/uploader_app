# 🚀 Quick Start - Modern YouTube & TikTok Uploader

## ⏱️ 2-Minute Setup

### Step 1: Install (30 seconds)
```bash
pip install PySide6 google-auth-oauthlib google-api-python-client
```

### Step 2: Launch (10 seconds)
```bash
python main.py
```

Select option: **4** (Modern Sidebar - YouTube + TikTok)

### Step 3: Upload Your First Video (90 seconds)
1. **Drag & drop** video into the upload zone
   - Or click "📂 Browse Files"
2. **Enter video details**:
   - Title: "My Awesome Video"
   - Description: "Check this out!"
   - Tags: "music, trending, shorts"
3. **Select video type**:
   - 📱 **YouTube Shorts (& TikTok)** ← Recommended
4. **Click Upload**
   - YouTube will ask you to login on first use
   - Follow the browser popup

✅ **Done!** Video uploads to both YouTube Shorts & TikTok!

---

## 🎯 What Just Happened

```
Your video (45 seconds, vertical)
    ↓
Modern UI App
    ├─ ✅ Validates video (15-60s, 9:16 aspect)
    ├─ ✅ Uploads to YouTube Shorts
    │   └─ Appears in YouTube Shorts feed (5-10 min)
    └─ ✅ Uploads to TikTok
        └─ Appears in your TikTok profile (immediately)
```

---

## 📱 UI Overview (5 seconds)

### Left Sidebar
```
▶️ Uploader
├─ 📤 Upload     ← Main upload interface
├─ 📊 History    ← View past uploads
├─ ⚙️ Settings   ← Manage accounts
└─ 🚪 Logout     ← Clear all credentials
```

### Upload Tab
```
📁 Drop video here
📝 Enter title, description, tags
📺 Choose: Shorts or Normal Video
🔒 Select privacy level
⏳ Watch progress bar
🚀 Click upload!
```

---

## 🎬 Common Tasks

### Upload a Short (Most Common)
```
1. Select video file
2. Choose "📱 YouTube Shorts (& TikTok)"
3. Enter title & tags
4. Click "🚀 Upload"
5. Videos appear on both platforms! ✨
```

### Upload a Long Video
```
1. Select video file
2. Choose "📺 Normal Video"
3. Enter details
4. Click upload
5. Video goes to YouTube only (any length)
```

### Switch YouTube Accounts
```
Settings tab → "🔑 Re-authenticate YouTube"
Follow login in browser
All future uploads use new account
```

### Setup TikTok (One-time)
```
Settings tab → "🔑 Setup TikTok Authentication"
Follow instructions:
  1. Get TikTok API token
  2. Create tiktok_credentials.json
  3. Save in same folder
3. Status shows: ✅ TikTok: Authenticated
```

### Logout Everything
```
Click "🚪 Logout" button (bottom of sidebar)
Confirm in dialog
Next upload requires re-login
```

---

## ⚙️ Settings Tab

### YouTube Section
- 🔑 **Re-authenticate**: Switch accounts
- Status shows: ✅ or ❌

### TikTok Section
- 🔑 **Setup Authentication**: Get API token
- 🚪 **Logout**: Clear TikTok credentials
- Status shows: ✅ or ❌

---

## 📊 Upload Requirements

### YouTube Shorts ✅
- **Duration**: 15-60 seconds
- **Resolution**: Vertical (9:16 aspect ratio)
- **File size**: < 500MB
- **Format**: MP4, MOV, AVI, MKV

### TikTok Shorts ✅
- **Duration**: 15-60 seconds
- **Resolution**: Vertical (9:16 aspect ratio)  
- **File size**: < 287.6MB
- **Format**: MP4 with H.264 codec

**💡 Tip**: Make your video 45 seconds, 1080×1920 resolution - perfect for both!

---

## 🆘 Quick Troubleshooting

### "YouTube: Not authenticated"
→ Click upload, follow browser login, try again

### "TikTok: Not authenticated"
→ Settings → "Setup TikTok Authentication"
→ Follow instructions to get API token

### "Video is too long"
→ Select "📺 Normal Video" type instead of Shorts

### "Upload failed: uploadLimitExceeded"
→ YouTube account hit daily limit
→ Try again tomorrow

### "Modern app won't start"
→ Run: `pip install PySide6`
→ Try again

---

## 🎨 UI Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| Click anywhere in drop zone | Browse files |
| Drag video into zone | Select file |
| Tab | Move between fields |
| Enter (in form) | Submit |
| Ctrl+R | Reset form |

---

## 📈 What Gets Uploaded

### YouTube Shorts
```
Title: "My Awesome Video"
Description: "Check this out!"
Tags: music, trending, shorts, #Shorts (auto-added)
Privacy: Unlisted (default)
Category: People
```

### TikTok
```
Caption: "My Awesome Video\n\nCheck this out!\n\n#music #trending #shorts"
Hashtags: Auto-formatted
Captions: From description
```

---

## 💾 Files Created

After first upload, you'll have:
```
credentials.json          ← YouTube (you created this)
token.pickle             ← YouTube token (auto-created)
tiktok_credentials.json  ← TikTok (you create this)
main.py, uploader_app_modern.py, etc. → Program files
```

⚠️ **Keep these safe!** They contain authentication info.

---

## 🔐 Security Notes

- ✅ Credentials stored locally only
- ✅ Never uploaded anywhere
- ✅ Safe to use on personal computer
- ❌ Don't commit credentials to GitHub
- ❌ Don't share these files

**To logout**: Click "🚪 Logout" or delete credential files

---

## 📚 Next Steps

1. **Understand Shorts**: Read [YOUTUBE_SHORTS_EXPLANATION.md](YOUTUBE_SHORTS_EXPLANATION.md)
2. **Setup TikTok**: Read [TIKTOK_SETUP.md](TIKTOK_SETUP.md)
3. **Full Guide**: Read [MODERN_UI_GUIDE.md](MODERN_UI_GUIDE.md)
4. **Video Optimization**: Visit YouTube Creator Academy

---

## 🎯 Success Metrics

After uploading a short:
- ✅ Video appears in YouTube Shorts feed (5-10 min)
- ✅ Video appears in TikTok profile (immediately)
- ✅ View count updates in real-time
- ✅ Comments appear after moderation
- ✅ Analytics available after 24 hours

---

## 💬 Common Questions

**Q: Can I use with any Google account?**
A: Yes! You can change accounts anytime via Settings.

**Q: Do I need to setup TikTok to use YouTube?**
A: No! YouTube works standalone. TikTok is optional.

**Q: Can I upload longer videos?**
A: Yes! Select "📺 Normal Video" for any length.

**Q: Will my videos be private?**
A: Default is "Unlisted" - change in Settings if desired.

**Q: Can I upload while offline?**
A: No - needs internet connection for both platforms.

**Q: What if upload fails?**
A: Check error message, fix issue, try again.

---

## 🎉 You're Ready!

Your uploader is:
- ✅ Installed
- ✅ Authenticated  
- ✅ Ready to upload
- ✅ Synced with YouTube & TikTok

**Start uploading now!**

```bash
python main.py
→ Select option 4
→ Drag video
→ Enter details
→ Click upload
→ Watch it go live! 🚀
```

---

**Version**: 2.0  
**Updated**: December 27, 2025  
**Status**: Ready to Use ✅

Need help? See [MODERN_UI_GUIDE.md](MODERN_UI_GUIDE.md) for detailed instructions.
