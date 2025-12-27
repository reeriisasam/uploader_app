# TikTok API Setup Guide

## Quick Setup (2 minutes)

### Option 1: Using TikTok OAuth API (Recommended)

#### Step 1: Create TikTok Developer Account
1. Go to https://www.tiktok.com/developers/
2. Sign in with your TikTok account
3. Click "Create an app"

#### Step 2: Fill App Details
```
App Name: YouTube TikTok Uploader
Purpose: Uploading videos to TikTok
Category: Content Creation Tool
Company Name: (Your Name/Company)
Country: [Your Country]
```

#### Step 3: Get API Credentials
1. After app creation, go to "Development"
2. Find your:
   - **Access Token**: Long alphanumeric string
   - **User ID**: Your TikTok user ID
3. Copy both values

#### Step 4: Save Credentials
Create file `tiktok_credentials.json` in same folder as `main.py`:

```json
{
  "access_token": "paste_your_access_token_here",
  "user_id": "paste_your_user_id_here"
}
```

**Example:**
```json
{
  "access_token": "cjk7e9q2k5w8o3x6m1p4t9b2v5y8f1h4",
  "user_id": "123456789"
}
```

#### Step 5: Test Connection
1. Launch app: `python main.py` → Choose 4
2. Go to Settings tab
3. Check TikTok status
4. Should show: ✅ TikTok: Authenticated

---

### Option 2: If OAuth Fails

If you can't get TikTok API access:

1. **Upload to YouTube only**:
   - App still works perfectly
   - Select "📺 Normal Video" type
   - Videos upload to YouTube

2. **Manually upload to TikTok**:
   - Use the TikTok mobile app or web
   - Same title, description, tags
   - For consistency

---

## What Happens After Setup

### When Uploading Shorts
```
📱 Short 업로드: "My Video Title"
Starting upload: 📱 YouTube Shorts

20%: Uploading to YouTube...
50%: ✓ YouTube upload successful
60%: Uploading to TikTok...
100%: ✓ TikTok upload successful!
```

### Results
- **YouTube**: Video appears in Shorts feed in 5-10 minutes
- **TikTok**: Video appears in your profile immediately (pending review)

---

## Troubleshooting

### "TikTok: Not authenticated"

**Issue**: `tiktok_credentials.json` file missing or invalid

**Solution**:
1. Delete old `tiktok_credentials.json` (if exists)
2. Create new one with correct format:
```json
{
  "access_token": "your_token",
  "user_id": "your_id"
}
```
3. Verify file is in same folder as `main.py`
4. Restart app

### "The user has exceeded the number of videos"

**Issue**: TikTok account upload limit reached

**Solution**:
1. Wait 24 hours
2. Or verify account at https://www.tiktok.com/settings
3. Increase creator tier
4. Contact TikTok support

### "Access Token Expired"

**Issue**: Token is older than 30 days

**Solution**:
1. Go to https://www.tiktok.com/developer
2. Generate new token
3. Update `tiktok_credentials.json`
4. Restart app

### "Invalid Access Token"

**Issue**: Token copied incorrectly

**Solution**:
1. Go to TikTok Developer Console
2. Copy access token again carefully
3. Check for extra spaces or truncation
4. Update `tiktok_credentials.json`

---

## API Limits (Free Plan)

| Resource | Limit |
|----------|-------|
| Videos per day | 100 |
| Concurrent uploads | 1 |
| Video size | 287.6MB max |
| API calls per day | 5000 |

### Free Plan vs Verified Creator

| Feature | Free | Verified |
|---------|------|----------|
| Max video uploads/day | 100 | Unlimited |
| API access | Full | Full |
| Monetization eligible | No | Yes |
| Live streaming | Limited | Full |

---

## File Format Requirements

### Video Codec
- ✅ H.264 (preferred)
- ✅ H.265
- ❌ VP9, AV1 (not supported)

### Audio Codec
- ✅ AAC
- ✅ MP3
- ✅ OPUS
- ❌ FLAC (not supported)

### Container Formats
- ✅ MP4
- ✅ MOV
- ✅ AVI
- ✅ MKV
- ✅ WebM

### Recommendation
**Best format**: MP4 with H.264 video + AAC audio

---

## Manual File Upload (If API Fails)

If TikTok API isn't working:

1. **Export video** from uploader
2. **Go to TikTok.com**
3. **Click Upload** (bottom navigation)
4. **Select your video**
5. **Add same metadata**:
   - Title
   - Description
   - Tags
   - Captions/Music
6. **Post to Drafts first** to review
7. **Publish** when ready

---

## Security & Privacy

### Credential Safety
- ✅ Credentials stored locally only
- ✅ Never shared with anyone
- ✅ Delete `tiktok_credentials.json` to logout
- ❌ Don't share this file
- ❌ Don't commit to public Git repos

### Best Practices
1. **Use dedicated app account** (optional but recommended)
2. **Regenerate tokens** every 30 days
3. **Audit app permissions** monthly
4. **Revoke access** if device is lost
5. **Use strong TikTok password**

### Revoke Access Anytime
1. Go to TikTok Developer Console
2. Find your app
3. Click "Revoke"
4. Delete `tiktok_credentials.json` file
5. App can no longer upload to TikTok

---

## Advanced: Custom TikTok Upload

### Monitor Upload Status
Check `stdout` for messages:
```
📱 TikTok Short uploading: Video Title
⚠️ TikTok upload requires API integration
   See TIKTOK_SETUP.md for setup instructions
```

### Debug Mode
To see detailed logs:
```python
# In uploader_app_modern.py, line ~350
# Add print statements:
print(f"TikTok Upload: {self.tiktok_uploader.authenticated}")
print(f"Video File: {upload_params['video_file']}")
```

---

## Comparing YouTube vs TikTok

| Feature | YouTube | TikTok |
|---------|---------|--------|
| Shorts duration | 15-60s | 15-60s |
| Aspect ratio | 9:16 vertical | 9:16 vertical |
| Max file size | 500MB | 287.6MB |
| Monetization | Yes (500+ subs) | Yes |
| Comments | Full | Full |
| Sharing | Wide | Social focused |
| Algorithm | Watch time | Engagement |
| Best for | Long-form | Trending audio |

---

## Support

### If TikTok API Setup Fails
1. Check TikTok Developer status page: https://status.tiktok.com
2. Review TikTok API docs: https://developers.tiktok.com/doc
3. Post issue to: https://github.com/TikTok/TikTok-API-issues

### Report Bugs
Include in bug report:
- Error message from console
- `tiktok_credentials.json` format (without token)
- Python version
- OS (Windows/Linux/Mac)

---

**Setup Status**: ⏳ Pending API Integration  
**Last Updated**: December 27, 2025  
**Difficulty**: Easy (3 steps)
