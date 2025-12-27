# YouTube Uploader - Desktop Application

A modern, feature-rich desktop application for uploading videos to YouTube with support for both Shorts and normal videos.

## Features

### 📹 Video Upload
- Upload videos to YouTube with full metadata
- Support for both **YouTube Shorts** and **Normal Videos**
- Drag-and-drop file selection
- Real-time upload progress tracking

### 📱 YouTube Shorts Support
- Optimized for vertical videos (9:16 aspect ratio)
- Enforced 15-60 second duration limit
- Automatic `#Shorts` tag addition
- Special handling for Shorts-specific requirements

### 🎨 Modern UI
- Clean, responsive Material Design-inspired interface
- Built with PySide6 for native desktop experience
- Organized sections: File, Settings, Privacy, Progress
- Real-time feedback and validation

### ⚙️ Video Settings
- **Title** (required)
- **Description** (optional, with preview)
- **Tags** (comma-separated, with preview)
- **Privacy Level**: Private, Unlisted, or Public
- **Video Type**: Shorts or Normal

### 🔐 Privacy & Security
- OAuth2 authentication with Google
- Secure credential management
- Support for multiple privacy levels
- Token refresh handling

## Installation

### Prerequisites
- Python 3.8 or higher
- YouTube Data API v3 credentials (see setup below)

### 1. Install Dependencies

For the modern desktop app:
```bash
pip install -r requirements_desktop.txt
```

Or install individually:
```bash
pip install PySide6 google-auth-oauthlib google-api-python-client
```

### 2. Setup YouTube API Credentials

1. Go to [Google Cloud Console](https://console.cloud.google.com)
2. Create a new project
3. Enable **YouTube Data API v3**
4. Create **OAuth 2.0 Client ID** (Desktop application)
5. Download the credentials as JSON
6. Rename to `credentials.json` and place in the project root directory

```
uploadvdoaauto/
├── credentials.json      # ← Place your OAuth credentials here
├── uploader_app.py
├── youtube_uploader.py
└── ...
```

## Usage

### Launch the Desktop App

```bash
python uploader_app.py
```

### Step-by-Step Upload

1. **Select Video**
   - Drag and drop your video file into the drop zone
   - Or click to browse and select from your computer
   - Supports: MP4, MOV, AVI, MKV, M4V

2. **Choose Video Type**
   - **Normal Video**: Any resolution, any length
   - **YouTube Shorts**: 15-60 seconds, vertical (9:16)

3. **Enter Video Details**
   - **Title**: Required field
   - **Description**: Optional metadata
   - **Tags**: Comma-separated (e.g., `python, tutorial, coding`)

4. **Set Privacy**
   - **🔒 Private**: Only you can see
   - **🔗 Unlisted**: Anyone with link can watch
   - **🌐 Public**: Anyone can find and watch

5. **Upload**
   - Click "Upload to YouTube"
   - Watch real-time progress
   - Get video ID and link upon completion

## Architecture

### Main Components

#### `YouTubeUploaderApp` (Main Window)
- Central orchestration
- UI initialization
- Authentication handling
- Upload coordination

#### `FileDropZone` (Widget)
- Drag-and-drop support
- File validation
- File selection dialog
- Visual feedback

#### `VideoInfoSection` (Widget)
- Title, description, tags input
- Tag preview with real-time update
- Input validation

#### `VideoTypeSection` (Widget)
- Radio button selection
- Shorts vs Normal choice
- Visual indicators

#### `PrivacySection` (Widget)
- Privacy level selection
- Dropdown with emoji indicators

#### `ProgressSection` (Widget)
- Progress bar (0-100%)
- Status text updates
- Success/error message display

#### `UploadWorker` (QThread)
- Background upload thread
- Prevents UI freezing
- Progress reporting
- Error handling

### Threading Model

The app uses PyQt threading to avoid UI freezing during upload:

```
Main Thread (UI)
    ↓
on_upload_clicked()
    ↓
UploadWorker Thread (Background)
    ├─ Calls youtube_uploader.upload_video()
    ├─ Emits progress_updated signals
    └─ Emits upload_finished signal
    ↓
Main Thread (Update UI)
```

## Code Integration Points

### Integrating with Your Backend

**Option 1: Direct YouTube API (Current)**
```python
# uploader_app.py uses YouTubeUploader directly
self.uploader = YouTubeUploader('credentials.json')
video_id = self.uploader.upload_video(...)
```

**Option 2: Custom Backend API**
Replace the UploadWorker to call your backend:
```python
def run(self):
    response = requests.post(
        'https://your-backend.com/api/upload',
        data=self.upload_params
    )
    # Handle response...
```

## Error Handling

The app handles common errors gracefully:

- **Missing credentials.json**: Clear warning with setup instructions
- **Authentication failure**: Error dialog with troubleshooting
- **Invalid file format**: Warning with supported formats
- **Upload timeout**: Retry mechanism and error message
- **Network errors**: Detailed error reporting

## Performance

- **Threading**: Upload doesn't freeze the UI
- **Progress Reporting**: Real-time updates (every 500ms)
- **Memory Efficient**: Streams large files without loading into memory
- **Responsive UI**: 60fps animation and transitions

## Troubleshooting

### "credentials.json not found"
→ Follow the YouTube API setup instructions above

### "Authentication failed"
→ Delete `token.pickle` and run the app again to re-authenticate

### "Invalid file type"
→ Ensure video is in supported format (MP4, MOV, AVI, MKV, M4V)

### "Upload fails silently"
→ Check console output for error details
→ Verify YouTube Data API is enabled in Google Cloud Console

### "UI is slow/frozen"
→ Upload is running in background - wait for completion
→ Check system resources (CPU, RAM, disk space)

## Video Requirements

### Normal Videos
- **Formats**: MP4, MOV, AVI, MKV, M4V
- **Duration**: 1 second to 12 hours
- **Resolution**: Any (480p to 8K)
- **File Size**: Up to 256GB

### YouTube Shorts
- **Formats**: MP4, MOV (vertical only)
- **Duration**: 15-60 seconds
- **Resolution**: 1080×1920 (9:16 aspect ratio) recommended
- **File Size**: Up to 500MB

## Keyboard Shortcuts

- **Ctrl+R**: Reset form
- **Ctrl+U**: Start upload
- **Ctrl+Q**: Quit application

## Tips & Best Practices

1. **Shorts Format**: Use vertical video (9:16) for best appearance
2. **Tags**: Use 5-10 relevant tags for better discoverability
3. **Descriptions**: Add timestamps in descriptions for long videos
4. **Privacy**: Start with "Unlisted" to test before going public
5. **Thumbnails**: Upload via YouTube Studio for custom thumbnails

## Limitations

- Progress tracking is simulated (YouTube API doesn't provide detailed progress)
- File size is limited by available disk space and YouTube limits
- Requires internet connection throughout upload
- OAuth token expires after 1 hour of inactivity

## Future Enhancements

- [ ] Batch upload multiple videos
- [ ] Scheduled uploads
- [ ] Custom thumbnail upload
- [ ] Playlist management
- [ ] Video analytics dashboard
- [ ] Automatic subtitle generation
- [ ] Trending topic suggestions

## Support

For issues or questions:
1. Check the README.md in the project root
2. Review error messages in the console
3. Verify your credentials.json is valid
4. Check YouTube Data API documentation

## License

This project is provided as-is for educational and personal use.

## Credits

Built with:
- **PySide6**: Modern Qt bindings for Python
- **Google API Client**: Official YouTube Data API v3 client
- **Python**: Cross-platform programming language
