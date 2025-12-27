"""
YouTube Uploader - Modern Desktop Application
Built with PySide6 for a modern, responsive UI
Supports both YouTube Shorts and Normal videos
"""

import sys
import os
import threading
import json
from pathlib import Path
from typing import Optional, Callable

from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QLineEdit, QTextEdit, QPushButton, QProgressBar, QComboBox,
    QRadioButton, QButtonGroup, QGroupBox, QFileDialog, QMessageBox,
    QListWidget, QListWidgetItem, QFrame, QScrollArea, QDialog,
    QCheckBox, QSpinBox, QDialogButtonBox
)
from PySide6.QtCore import Qt, QThread, Signal, QSize, QTimer, QMimeData, QUrl
from PySide6.QtGui import QIcon, QFont, QColor, QDragEnterEvent, QDropEvent, QPixmap
from PySide6.QtCore import QEvent

from youtube_uploader import YouTubeUploader


class LoginDialog(QDialog):
    """Login dialog for Google authentication"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("YouTube Uploader - Login")
        self.setGeometry(300, 300, 500, 250)
        self.setModal(True)
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(15)
        
        # Title
        title = QLabel("🔐 Google Login Required")
        title.setFont(QFont("Arial", 18, QFont.Weight.Bold))
        layout.addWidget(title)
        
        # Description
        desc = QLabel(
            "Please log in with your Google account to upload videos to YouTube.\n\n"
            "Your credentials will be stored securely and used only for uploading."
        )
        desc.setFont(QFont("Arial", 10))
        desc.setWordWrap(True)
        layout.addWidget(desc)
        
        layout.addSpacing(10)
        
        # Login button
        self.login_btn = QPushButton("🔑 Login with Google")
        self.login_btn.setMinimumHeight(45)
        self.login_btn.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        self.login_btn.setStyleSheet("""
            QPushButton {
                background-color: #4285F4;
                color: white;
                border: none;
                border-radius: 5px;
                padding: 10px;
            }
            QPushButton:hover {
                background-color: #357AE8;
            }
            QPushButton:pressed {
                background-color: #2D5AC9;
            }
        """)
        self.login_btn.clicked.connect(self.accept)
        layout.addWidget(self.login_btn)
        
        # Exit button
        self.exit_btn = QPushButton("Exit")
        self.exit_btn.setMinimumHeight(40)
        self.exit_btn.setFont(QFont("Arial", 11))
        self.exit_btn.clicked.connect(self.reject)
        layout.addWidget(self.exit_btn)
        
        layout.addStretch()


class UploadWorker(QThread):
    """Worker thread for handling YouTube upload without blocking UI"""
    
    progress_updated = Signal(int)
    upload_finished = Signal(dict)  # {'success': bool, 'video_id': str, 'error': str}
    
    def __init__(self, uploader: YouTubeUploader, upload_params: dict):
        super().__init__()
        self.uploader = uploader
        self.upload_params = upload_params
        self.is_cancelled = False
    
    def run(self):
        """Execute upload in background thread"""
        try:
            # Simulate progress reporting (YouTube API doesn't provide detailed progress)
            # In production, you'd hook into the MediaFileUpload's resumable upload progress
            self.progress_updated.emit(10)
            
            # Call the actual upload function
            video_id = self.uploader.upload_video(
                video_file=self.upload_params['video_file'],
                title=self.upload_params['title'],
                description=self.upload_params.get('description', ''),
                tags=self.upload_params.get('tags', []),
                category_id=self.upload_params.get('category_id', '22'),
                privacy_status=self.upload_params.get('privacy_status', 'unlisted'),
                is_short=self.upload_params.get('is_short', False)
            )
            
            self.progress_updated.emit(100)
            
            if video_id:
                self.upload_finished.emit({
                    'success': True,
                    'video_id': video_id,
                    'error': None
                })
            else:
                self.upload_finished.emit({
                    'success': False,
                    'video_id': None,
                    'error': 'Upload failed. Please check the console for details.'
                })
        
        except Exception as e:
            self.progress_updated.emit(0)
            self.upload_finished.emit({
                'success': False,
                'video_id': None,
                'error': str(e)
            })
    
    def cancel(self):
        """Cancel the upload"""
        self.is_cancelled = True


class FileDropZone(QFrame):
    """Custom widget for drag-and-drop file selection"""
    
    file_selected = Signal(str)  # Emits file path
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setAcceptDrops(True)
        self.setStyleSheet("""
            FileDropZone {
                border: 2px dashed #1976d2;
                border-radius: 8px;
                background-color: #f5f5f5;
            }
            FileDropZone:hover {
                background-color: #e3f2fd;
            }
        """)
        
        self.selected_file = None
        self.setup_ui()
    
    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(12)
        
        # Icon/Label
        icon_label = QLabel("🎬")
        icon_label.setFont(QFont("Arial", 48))
        icon_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # Title
        title = QLabel("Drag and drop video here")
        title.setFont(QFont("Arial", 14, QFont.Weight.Bold))
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # Subtitle
        subtitle = QLabel("or click to browse")
        subtitle.setFont(QFont("Arial", 11))
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle.setStyleSheet("color: #666;")
        
        # File info
        self.file_info = QLabel("No file selected")
        self.file_info.setFont(QFont("Arial", 10))
        self.file_info.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.file_info.setStyleSheet("color: #999;")
        
        layout.addWidget(icon_label)
        layout.addWidget(title)
        layout.addWidget(subtitle)
        layout.addWidget(self.file_info)
        
        self.setCursor(Qt.CursorShape.PointingHandCursor)
    
    def dragEnterEvent(self, event: QDragEnterEvent):
        if event.mimeData().hasUrls():
            event.acceptProposedAction()
    
    def dropEvent(self, event: QDropEvent):
        urls = event.mimeData().urls()
        if urls:
            file_path = urls[0].toLocalFile()
            if file_path.endswith(('.mp4', '.mov', '.avi', '.mkv', '.m4v')):
                self.selected_file = file_path
                file_name = Path(file_path).name
                self.file_info.setText(f"✓ {file_name}")
                self.file_info.setStyleSheet("color: #4caf50; font-weight: bold;")
                self.file_selected.emit(file_path)
            else:
                QMessageBox.warning(self, "Invalid Format", 
                                  "Please select a valid video file (MP4, MOV, AVI, MKV)")
    
    def mousePressEvent(self, event):
        file_dialog = QFileDialog()
        file_path, _ = file_dialog.getOpenFileName(
            self, "Select Video File", "",
            "Video Files (*.mp4 *.mov *.avi *.mkv *.m4v);;All Files (*)"
        )
        if file_path:
            self.selected_file = file_path
            file_name = Path(file_path).name
            self.file_info.setText(f"✓ {file_name}")
            self.file_info.setStyleSheet("color: #4caf50; font-weight: bold;")
            self.file_selected.emit(file_path)


class VideoInfoSection(QGroupBox):
    """Section for video metadata input"""
    
    def __init__(self, parent=None):
        super().__init__("Video Information", parent)
        self.setup_ui()
    
    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setSpacing(12)
        
        # Title
        layout.addWidget(QLabel("Video Title *"))
        self.title_input = QLineEdit()
        self.title_input.setPlaceholderText("Enter video title (required)")
        self.title_input.setMinimumHeight(40)
        layout.addWidget(self.title_input)
        
        # Description
        layout.addWidget(QLabel("Description"))
        self.description_input = QTextEdit()
        self.description_input.setPlaceholderText("Enter video description (optional)")
        self.description_input.setMinimumHeight(100)
        self.description_input.setMaximumHeight(150)
        layout.addWidget(self.description_input)
        
        # Tags
        layout.addWidget(QLabel("Tags"))
        tags_layout = QHBoxLayout()
        self.tags_input = QLineEdit()
        self.tags_input.setPlaceholderText("Enter tags separated by commas")
        self.tags_input.setMinimumHeight(40)
        tags_layout.addWidget(self.tags_input)
        layout.addLayout(tags_layout)
        
        # Tags preview
        self.tags_list = QListWidget()
        self.tags_list.setMaximumHeight(80)
        self.tags_input.textChanged.connect(self.update_tags_preview)
        layout.addWidget(self.tags_list)
    
    def update_tags_preview(self):
        """Update tags list widget based on input"""
        self.tags_list.clear()
        tags_text = self.tags_input.text()
        if tags_text:
            tags = [tag.strip() for tag in tags_text.split(',') if tag.strip()]
            for tag in tags:
                self.tags_list.addItem(f"#{tag}")
    
    def get_data(self):
        """Return all video info"""
        tags_text = self.tags_input.text()
        tags = [tag.strip() for tag in tags_text.split(',')] if tags_text else []
        
        return {
            'title': self.title_input.text(),
            'description': self.description_input.toPlainText(),
            'tags': tags
        }


class VideoTypeSection(QGroupBox):
    """Section for selecting video type"""
    
    def __init__(self, parent=None):
        super().__init__("Video Type", parent)
        self.setup_ui()
    
    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setSpacing(16)
        
        # Button group
        self.button_group = QButtonGroup(self)
        
        # Normal video option
        normal_layout = QHBoxLayout()
        self.normal_radio = QRadioButton()
        self.normal_radio.setChecked(True)
        normal_layout.addWidget(self.normal_radio)
        normal_label = QLabel("📺 Normal Video\nAny resolution, any length")
        normal_label.setStyleSheet("color: #333;")
        normal_layout.addWidget(normal_label)
        normal_frame = QFrame()
        normal_frame.setStyleSheet("""
            QFrame {
                border: 1px solid #ddd;
                border-radius: 6px;
                padding: 12px;
            }
            QFrame:hover {
                background-color: #f9f9f9;
            }
        """)
        normal_frame.setLayout(normal_layout)
        layout.addWidget(normal_frame)
        self.button_group.addButton(self.normal_radio, 0)
        
        # Shorts option
        shorts_layout = QHBoxLayout()
        self.shorts_radio = QRadioButton()
        shorts_layout.addWidget(self.shorts_radio)
        shorts_label = QLabel("📱 YouTube Shorts\n15-60 seconds, vertical (9:16)")
        shorts_label.setStyleSheet("color: #333;")
        shorts_layout.addWidget(shorts_label)
        shorts_frame = QFrame()
        shorts_frame.setStyleSheet("""
            QFrame {
                border: 1px solid #ddd;
                border-radius: 6px;
                padding: 12px;
            }
            QFrame:hover {
                background-color: #f9f9f9;
            }
        """)
        shorts_frame.setLayout(shorts_layout)
        layout.addWidget(shorts_frame)
        self.button_group.addButton(self.shorts_radio, 1)
    
    def get_video_type(self):
        """Return selected video type"""
        return 'short' if self.shorts_radio.isChecked() else 'normal'


class PrivacySection(QGroupBox):
    """Section for privacy settings"""
    
    def __init__(self, parent=None):
        super().__init__("Privacy Settings", parent)
        self.setup_ui()
    
    def setup_ui(self):
        layout = QHBoxLayout(self)
        layout.setSpacing(20)
        
        layout.addWidget(QLabel("Visibility:"))
        
        self.privacy_combo = QComboBox()
        self.privacy_combo.addItems(['🔒 Private', '🔗 Unlisted', '🌐 Public'])
        self.privacy_combo.setMinimumWidth(200)
        layout.addWidget(self.privacy_combo)
        
        layout.addStretch()
    
    def get_privacy(self):
        """Return selected privacy status"""
        options = {'🔒 Private': 'private', '🔗 Unlisted': 'unlisted', '🌐 Public': 'public'}
        return options.get(self.privacy_combo.currentText(), 'unlisted')


class ProgressSection(QGroupBox):
    """Section for displaying upload progress"""
    
    def __init__(self, parent=None):
        super().__init__("Upload Progress", parent)
        self.setup_ui()
    
    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setSpacing(12)
        
        # Progress bar
        self.progress_bar = QProgressBar()
        self.progress_bar.setMinimum(0)
        self.progress_bar.setMaximum(100)
        self.progress_bar.setValue(0)
        self.progress_bar.setStyleSheet("""
            QProgressBar {
                border: 1px solid #ddd;
                border-radius: 6px;
                text-align: center;
                height: 30px;
            }
            QProgressBar::chunk {
                background-color: #4caf50;
            }
        """)
        layout.addWidget(self.progress_bar)
        
        # Status text
        self.status_label = QLabel("Ready to upload")
        self.status_label.setStyleSheet("color: #666; font-size: 12px;")
        layout.addWidget(self.status_label)
        
        # Result message
        self.result_label = QLabel("")
        self.result_label.setStyleSheet("color: #4caf50; font-weight: bold;")
        self.result_label.setWordWrap(True)
        layout.addWidget(self.result_label)
        
        self.setEnabled(False)
    
    def update_progress(self, value: int):
        """Update progress bar"""
        self.progress_bar.setValue(value)
        self.status_label.setText(f"Uploading... {value}%")
    
    def set_success(self, video_id: str):
        """Show success message"""
        self.progress_bar.setValue(100)
        self.status_label.setText("Upload completed!")
        self.result_label.setText(f"✓ Video ID: {video_id}\nWatch: https://youtu.be/{video_id}")
        self.result_label.setStyleSheet("color: #4caf50; font-weight: bold; padding: 10px; background-color: #e8f5e9; border-radius: 6px;")
    
    def set_error(self, error_msg: str):
        """Show error message"""
        self.progress_bar.setValue(0)
        self.status_label.setText("Upload failed")
        self.result_label.setText(f"✗ Error: {error_msg}")
        self.result_label.setStyleSheet("color: #f44336; font-weight: bold; padding: 10px; background-color: #ffebee; border-radius: 6px;")


class YouTubeUploaderApp(QMainWindow):
    """Main application window"""
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("YouTube Uploader")
        self.setGeometry(100, 100, 900, 1200)
        
        # YouTube uploader instance
        self.uploader: Optional[YouTubeUploader] = None
        self.upload_worker: Optional[UploadWorker] = None
        
        # Setup UI
        self.setup_ui()
        self.apply_styles()
        
        # Initialize uploader
        self.init_uploader()
    
    def setup_ui(self):
        """Setup main UI layout"""
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(16)
        
        # Top bar with header and logout button
        top_bar = QHBoxLayout()
        
        header_layout = QVBoxLayout()
        header = QLabel("📱 YouTube Video Uploader")
        header.setFont(QFont("Arial", 24, QFont.Weight.Bold))
        header_layout.addWidget(header)
        
        subtitle = QLabel("Upload videos to YouTube with support for Shorts and normal videos")
        subtitle.setFont(QFont("Arial", 11))
        subtitle.setStyleSheet("color: #666;")
        header_layout.addWidget(subtitle)
        
        # Account info label
        self.account_info = QLabel("Not logged in")
        self.account_info.setFont(QFont("Arial", 9))
        self.account_info.setStyleSheet("color: #0066cc;")
        header_layout.addWidget(self.account_info)
        
        top_bar.addLayout(header_layout, 1)
        
        # Right side buttons
        button_layout = QVBoxLayout()
        
        # Switch account button
        self.switch_account_btn = QPushButton("🔄 Switch Account")
        self.switch_account_btn.setMaximumWidth(150)
        self.switch_account_btn.setFont(QFont("Arial", 9))
        self.switch_account_btn.clicked.connect(self.switch_account)
        self.switch_account_btn.hide()
        button_layout.addWidget(self.switch_account_btn)
        
        # Logout button
        self.logout_btn = QPushButton("🚪 Logout")
        self.logout_btn.setMaximumWidth(150)
        self.logout_btn.setFont(QFont("Arial", 9))
        self.logout_btn.setStyleSheet("""
            QPushButton {
                background-color: #f44336;
                color: white;
                border: none;
                border-radius: 3px;
            }
            QPushButton:hover {
                background-color: #da190b;
            }
        """)
        self.logout_btn.clicked.connect(self.logout)
        self.logout_btn.hide()
        button_layout.addWidget(self.logout_btn)
        
        button_layout.addStretch()
        top_bar.addLayout(button_layout)
        
        main_layout.addLayout(top_bar)
        main_layout.addSpacing(10)
        
        # Scroll area for content
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll_content = QWidget()
        scroll_layout = QVBoxLayout(scroll_content)
        scroll_layout.setSpacing(16)
        
        # File drop zone
        self.file_drop = FileDropZone()
        self.file_drop.file_selected.connect(self.on_file_selected)
        scroll_layout.addWidget(self.file_drop)
        
        # Video type selection
        self.video_type_section = VideoTypeSection()
        scroll_layout.addWidget(self.video_type_section)
        
        # Video info
        self.video_info = VideoInfoSection()
        scroll_layout.addWidget(self.video_info)
        
        # Privacy
        self.privacy_section = PrivacySection()
        scroll_layout.addWidget(self.privacy_section)
        
        # Progress section
        self.progress_section = ProgressSection()
        scroll_layout.addWidget(self.progress_section)
        
        scroll_layout.addStretch()
        scroll.setWidget(scroll_content)
        main_layout.addWidget(scroll)
        
        # Action buttons
        button_layout = QHBoxLayout()
        button_layout.setSpacing(12)
        
        self.reset_btn = QPushButton("Reset")
        self.reset_btn.setMinimumHeight(45)
        self.reset_btn.clicked.connect(self.reset_form)
        button_layout.addWidget(self.reset_btn)
        
        button_layout.addStretch()
        
        self.upload_btn = QPushButton("Upload to YouTube")
        self.upload_btn.setMinimumHeight(45)
        self.upload_btn.setMinimumWidth(200)
        self.upload_btn.clicked.connect(self.on_upload_clicked)
        button_layout.addWidget(self.upload_btn)
        
        main_layout.addLayout(button_layout)
    
    def apply_styles(self):
        """Apply modern stylesheet to app"""
        self.setStyleSheet("""
            QMainWindow {
                background-color: #fafafa;
            }
            QGroupBox {
                font-weight: bold;
                border: 1px solid #e0e0e0;
                border-radius: 8px;
                padding-top: 10px;
                margin-top: 10px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 3px 0 3px;
            }
            QLabel {
                color: #333;
            }
            QLineEdit, QTextEdit, QComboBox {
                border: 1px solid #ddd;
                border-radius: 6px;
                padding: 8px;
                background-color: white;
            }
            QLineEdit:focus, QTextEdit:focus, QComboBox:focus {
                border: 2px solid #1976d2;
                background-color: #f5f5f5;
            }
            QPushButton {
                background-color: #1976d2;
                color: white;
                border: none;
                border-radius: 6px;
                font-weight: bold;
                padding: 10px 20px;
            }
            QPushButton:hover {
                background-color: #1565c0;
            }
            QPushButton:pressed {
                background-color: #0d47a1;
            }
            QPushButton:disabled {
                background-color: #ccc;
                color: #999;
            }
            QRadioButton {
                spacing: 5px;
            }
            QListWidget {
                border: 1px solid #e0e0e0;
                border-radius: 6px;
                background-color: white;
            }
        """)
    
    def init_uploader(self):
        """Initialize YouTube uploader with login dialog"""
        try:
            if not os.path.exists('credentials.json'):
                QMessageBox.warning(
                    self, "Credentials Not Found",
                    "credentials.json not found.\n\n"
                    "Please follow the setup instructions in README.md to create OAuth credentials."
                )
                return
            
            # Show login dialog
            login_dialog = LoginDialog(self)
            if login_dialog.exec() != QDialog.Accepted:
                QMessageBox.information(self, "Login Cancelled", "Application will exit.")
                self.close()
                return
            
            # Create uploader instance
            self.uploader = YouTubeUploader('credentials.json')
            
            # Update account info in UI
            self.update_account_info()
            
            # Show logout and switch buttons
            self.logout_btn.show()
            self.switch_account_btn.show()
            
            QMessageBox.information(self, "Success", "✓ Authentication successful!")
        
        except Exception as e:
            QMessageBox.critical(
                self, "Authentication Error",
                f"Failed to authenticate with YouTube:\n{str(e)}\n\n"
                "Please check your credentials.json file."
            )
    
    def update_account_info(self):
        """Update account info display"""
        try:
            # Try to get user email from token
            if self.uploader and hasattr(self.uploader, 'youtube'):
                # Get authenticated user info
                request = self.uploader.youtube.channels().list(
                    part='snippet',
                    mine=True
                )
                response = request.execute()
                if response['items']:
                    channel = response['items'][0]
                    title = channel['snippet']['title']
                    self.account_info.setText(f"✓ Logged in as: {title}")
                    self.account_info.setStyleSheet("color: #0066cc; font-weight: bold;")
        except:
            self.account_info.setText("✓ Logged in")
            self.account_info.setStyleSheet("color: #0066cc; font-weight: bold;")
    
    def logout(self):
        """Logout and clear authentication"""
        reply = QMessageBox.question(
            self, "Confirm Logout",
            "Are you sure you want to logout?\n\n"
            "You will need to login again to upload videos.",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            # Remove token file
            if os.path.exists('token.pickle'):
                os.remove('token.pickle')
            
            # Clear uploader
            self.uploader = None
            
            # Update UI
            self.account_info.setText("Not logged in")
            self.account_info.setStyleSheet("color: #999;")
            self.logout_btn.hide()
            self.switch_account_btn.hide()
            
            # Disable upload section
            self.upload_btn.setEnabled(False)
            
            QMessageBox.information(self, "Logged Out", "You have been logged out successfully.")
            
            # Re-initialize to show login dialog
            self.init_uploader()
    
    def switch_account(self):
        """Switch to a different Google account"""
        reply = QMessageBox.question(
            self, "Switch Account",
            "This will log you out and allow you to login with a different Google account.\n\n"
            "Continue?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            self.logout()
    
    def on_file_selected(self, file_path: str):
        """Handle file selection"""
        self.selected_file = file_path
        print(f"File selected: {file_path}")
    
    def on_upload_clicked(self):
        """Handle upload button click"""
        # Validation
        if not self.file_drop.selected_file:
            QMessageBox.warning(self, "Missing File", "Please select a video file.")
            return
        
        video_info = self.video_info.get_data()
        if not video_info['title']:
            QMessageBox.warning(self, "Missing Title", "Please enter a video title.")
            return
        
        if not self.uploader:
            QMessageBox.critical(self, "Not Authenticated", 
                               "YouTube authentication failed. Please check your credentials.")
            return
        
        # Warn if selecting Shorts
        if self.video_type_section.get_video_type() == 'short':
            # Validate Shorts requirements
            is_valid, message, properties = self.uploader.validate_shorts_requirements(
                self.file_drop.selected_file
            )
            
            # Build detailed warning message
            details = []
            if properties.get('width') and properties.get('height'):
                w, h = properties['width'], properties['height']
                ratio = properties.get('aspect_ratio', 0)
                details.append(f"• Resolution: {w}×{h} (ratio: {ratio:.2f})")
            if properties.get('duration'):
                details.append(f"• Duration: {int(properties['duration'])} seconds")
            if properties.get('file_size_mb'):
                details.append(f"• File size: {properties['file_size_mb']:.1f}MB")
            
            warning_msg = (
                f"{message}\n\n"
                "YouTube Shorts Requirements:\n"
                "✓ Resolution: Vertical 9:16 (e.g., 1080×1920)\n"
                "✓ Duration: 15-60 seconds\n"
                "✓ File size: < 500MB\n\n"
            )
            
            if details:
                warning_msg += "Your video:\n" + "\n".join(details) + "\n\n"
            
            warning_msg += "Proceed with upload?"
            
            reply = QMessageBox.warning(
                self,
                "Shorts Requirements Check",
                warning_msg,
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
            )
            if reply == QMessageBox.StandardButton.No:
                return
        # Disable buttons
        self.upload_btn.setEnabled(False)
        self.reset_btn.setEnabled(False)
        self.progress_section.setEnabled(True)
        
        # Determine upload type
        video_type = self.video_type_section.get_video_type()
        is_short = (video_type == 'short')
        
        # Prepare upload parameters with correct type
        upload_params = {
            'video_file': self.file_drop.selected_file,
            'title': video_info['title'],
            'description': video_info['description'],
            'tags': video_info['tags'],
            'category_id': '22',
            'privacy_status': self.privacy_section.get_privacy(),
            'is_short': is_short  # True for Shorts, False for Normal Video
        }
        
        # Log upload type for debugging
        upload_type_label = "📱 YouTube Shorts" if is_short else "📺 Normal Video"
        print(f"Starting upload: {upload_type_label}")
        
        # Start upload worker
        self.upload_worker = UploadWorker(self.uploader, upload_params)
        self.upload_worker.progress_updated.connect(self.progress_section.update_progress)
        self.upload_worker.upload_finished.connect(self.on_upload_finished)
        self.upload_worker.start()
    
    def on_upload_finished(self, result: dict):
        """Handle upload completion"""
        self.upload_btn.setEnabled(True)
        self.reset_btn.setEnabled(True)
        
        if result['success']:
            self.progress_section.set_success(result['video_id'])
            QMessageBox.information(
                self, "Upload Successful",
                f"Video uploaded successfully!\n\n"
                f"Video ID: {result['video_id']}\n"
                f"Watch: https://youtu.be/{result['video_id']}"
            )
        else:
            self.progress_section.set_error(result['error'])
            QMessageBox.critical(self, "Upload Failed", f"Error: {result['error']}")
    
    def reset_form(self):
        """Reset all form fields"""
        self.file_drop.selected_file = None
        self.file_drop.file_info.setText("No file selected")
        self.file_drop.file_info.setStyleSheet("color: #999;")
        self.video_info.title_input.clear()
        self.video_info.description_input.clear()
        self.video_info.tags_input.clear()
        self.video_info.tags_list.clear()
        self.video_type_section.normal_radio.setChecked(True)
        self.progress_section.setEnabled(False)
        self.progress_section.progress_bar.setValue(0)
        self.progress_section.status_label.setText("Ready to upload")
        self.progress_section.result_label.setText("")


def main():
    """Entry point for the application"""
    app = QApplication(sys.argv)
    
    # Set application icon and info
    app.setApplicationName("YouTube Uploader")
    app.setApplicationVersion("1.0.0")
    
    # Create and show main window
    window = YouTubeUploaderApp()
    window.show()
    
    sys.exit(app.exec())


if __name__ == '__main__':
    main()
