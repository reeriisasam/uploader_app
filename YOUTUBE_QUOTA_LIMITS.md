# 📊 YouTube Upload Quota & Limits

## Current Error

```
HttpError 400: "The user has exceeded the number of videos they may upload"
Reason: uploadLimitExceeded
```

---

## What Happened

YouTube has **rate limits** to prevent spam and abuse:
- Your account hit the upload limit
- You must wait before uploading more videos
- This is a YouTube policy, not an app issue

---

## Daily Quota System

### Account Type Limits

| Account Type | Limit | Details |
|---|---|---|
| 🆕 New Account (<1 month) | 100-200/day | Very new accounts have strict limits |
| 📱 Standard Account | 500-1000/day | Verified, normal use |
| ✅ Verified Account | 2000+/day | Phone verified, good standing |
| ⭐ Partner Account | Unlimited | YouTube Partners, high trust |
| 🚫 Flagged Account | Limited | Detected spam/abuse behavior |

### Quota Reset Time

- ⏰ **Resets:** Midnight PT (Pacific Time) daily
- 📅 **Not hourly:** Must wait full 24 hours
- 🔄 **Automatic:** No action needed, just wait

---

## ✅ Solutions

### Solution 1: Wait 24 Hours (Easiest)

**What to do:**
1. Close the app
2. Wait until tomorrow
3. Try uploading again

**Timeline:**
- Error occurs: Monday 10 AM
- Quota resets: Tuesday 12 AM PT
- Can upload again: Tuesday 12:01 AM PT

---

### Solution 2: Verify Your Account (Best)

**Why it helps:**
- Increases daily quota
- Unlocks more features
- Improves account trust

**How to verify:**
1. Go to https://www.youtube.com
2. Click your profile → Settings
3. Left menu → Channel → Verification
4. Click "Verify account"
5. Choose verification method (phone, email, etc.)
6. Complete verification
7. Quota increases immediately

**Expected new limits:**
- ✅ 500-1000+ videos per day
- ✅ Full feature access
- ✅ Better account standing

---

### Solution 3: Contact YouTube Support

**When to use:** If you believe the limit is wrong

**How to contact:**
1. Go to https://support.google.com/youtube
2. Select "Upload limit" issue
3. Click "Contact us"
4. Explain your situation:
   - How many videos you're uploading
   - Why you need higher limits
   - Business/educational use case
5. Submit and wait for response

**Response time:** 3-7 business days

---

### Solution 4: Use Different Account (Temporary)

**For testing only:**
1. Create second YouTube account
2. Verify the account
3. Use that account for uploads
4. (Not recommended for production)

---

## Prevention Tips

### Monitor Your Usage

```python
# Check before uploading
# Count videos uploaded today
# If >80% of quota, slow down or wait
```

### Spread Out Uploads

**Bad:** Upload 200 videos in 1 hour
**Good:** Upload 20 videos per hour over 10 hours

### Batch Uploads Efficiently

1. Prepare videos beforehand
2. Schedule uploads across week
3. Don't upload in batches during testing

---

## Common Mistakes

### ❌ Creating Multiple Accounts

**Problem:** YouTube bans networks of accounts for abuse
**Solution:** Use one verified account

### ❌ Uploading Same Video Multiple Times

**Problem:** Looks like spam, triggers limits
**Solution:** Upload unique content each time

### ❌ Rapid Uploads (100+ in 1 hour)

**Problem:** Spam detection flags the account
**Solution:** Space uploads out (max ~20-30/hour)

### ❌ Using Unauthorized API Keys

**Problem:** Quota shared across all apps using your credentials
**Solution:** One project per API key

---

## Check Your Current Status

### In YouTube Studio

1. Go to youtube.com/studio
2. Settings → Channel → Features
3. Look for:
   - ✅ "Channel verified" (shows your quota is higher)
   - ⚠️ "Verify account" (means quota is lower)
   - 🚫 "Verification required" (account limited)

### Quota Information

Unfortunately, YouTube **doesn't publicly show exact quota numbers**. You only know:
- ✅ Success: "Video uploaded"
- ❌ Failure: "uploadLimitExceeded"

---

## API Quota (Different from Upload Quota)

### YouTube API also has quota

**Not the same as upload limit!**

API Quota:
- 💾 10,000 units/day (free tier)
- 📊 Each upload = ~1,500-2,500 units
- 🔄 Resets daily

Upload Quota:
- 📺 100-2000+ videos/day
- ⚠️ Separate from API quota
- 🔄 Resets daily

### Typical Usage

```
Uploading 1 video:
- Uses ~2,000 API units
- Uses 1 upload slot

Can do:
- ~5 uploads with free API quota
- 100-2000+ uploads quota

Whichever limit is hit first stops you
```

---

## Timeline: From Error to Resolution

### Immediate (Right Now)

1. Error received: `uploadLimitExceeded`
2. Check YouTube Studio to see if account is verified
3. If not verified: **Verify now** (takes 15 minutes)
4. If verified: **Wait 24 hours**

### Short Term (Next Few Hours)

- ❌ Uploading will still fail
- ✅ Prepare more videos
- ✅ Plan upload schedule
- ✅ Verify account if not done

### Medium Term (24 Hours Later)

- ✅ Quota resets at midnight PT
- ✅ Try uploading again
- ✅ Monitor to stay below new quota

### Long Term (Going Forward)

- ✅ Space out uploads
- ✅ Verify account (if not done)
- ✅ Monitor quota usage
- ✅ Contact support if needed

---

## Troubleshooting

### Q: How long until I can upload again?
**A:** Until next day midnight PT

### Q: Can I upload to a different channel?
**A:** Yes, if you have multiple accounts, but don't create new ones for abuse

### Q: Will verifying my account unlock quota immediately?
**A:** Yes, verification takes ~15 minutes

### Q: Why didn't I know about this limit earlier?
**A:** New accounts have very low limits to prevent spam

### Q: Is there a way to bypass this?
**A:** No, this is a YouTube security policy

### Q: Can the app show my quota?
**A:** YouTube API doesn't expose quota numbers publicly

---

## For Business Users

### If You Upload Many Videos Daily

**Recommended approach:**
1. ✅ Verify your account
2. ✅ Apply for YouTube Partner status
3. ✅ Contact YouTube for business quota increase
4. ✅ Build upload schedule tool
5. ✅ Implement queue system in app

### Implementation Example

```python
# In uploader app
if upload_count >= 80% of daily_quota:
    show_warning("Approaching quota limit")
    show_next_reset_time()
    queue_remaining_uploads()
```

---

## Need More Help?

| Issue | Solution |
|---|---|
| Want higher quota | Verify account at youtube.com |
| Reached limit | Wait 24 hours OR verify account |
| Specific situation | Contact YouTube Support |
| App issue | Check youtube_uploader.py logs |
| Quota calculation | Review YouTube API documentation |

---

## Quick Reference

### Upload Limit Error

```
Error: "The user has exceeded the number of videos they may upload"
Code: uploadLimitExceeded (HTTP 400)
Cause: Hit daily upload quota
Fix: Verify account OR wait 24 hours
```

### API Quota Error (Different)

```
Error: "Quota exceeded for quota metric 'Youtube Video Upload API'"
Code: quotaExceeded (HTTP 403)
Cause: Hit API quota
Fix: Wait 24 hours (API quota resets)
```

---

**Last Updated:** December 27, 2025
**Status:** Complete Reference
