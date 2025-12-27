"""
YouTube & TikTok Uploader - Modern Sidebar UI
Built with PySide6 - Modern design with sidebar navigation
Supports YouTube Shorts + TikTok uploads
"""

import sys
import os
import threading
from pathlib import Path
from typing import Optional

from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QLineEdit, QTextEdit, QPushButton, QProgressBar, QComboBox,
    QRadioButton, QButtonGroup, QGroupBox, QFileDialog, QMessageBox,
    QFrame, QScrollArea, QDialog, QListWidget, QListWidgetItem,
    QTabWidget
)
from PySide6.QtCore import Qt, QThread, Signal, QSize, QTimer, QRect
from PySide6.QtGui import QIcon, QFont, QColor, QPixmap, QLinearGradient

from youtube_uploader import YouTubeUploader
from tiktok_uploader import TikTokUploader


class SidebarButton(QPushButton):
    """Custom sidebar button with hover effects"""
    
    def __init__(self, icon: str, text: str, parent=None):
        super().__init__(text, parent)
        self.setFont(QFont("Segoe UI", 11, QFont.Weight.Normal))
        self.setMinimumHeight(50)
        self.setMinimumWidth(180)
        self.setIconSize(QSize(24, 24))
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        
        # Styling
        self.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                border: none;
                color: #666;
                padding: 12px 15px;
                border-radius: 8px;
                text-align: left;
            }
            QPushButton:hover {
                background-color: #f0f0f0;
                color: #333;
            }
            QPushButton:pressed {
                background-color: #e0e0e0;
            }
        """)


class FileDropZone(QFrame):
    """Drag-drop zone for file selection"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.selected_file = None
        
        self.setStyleSheet("""
            QFrame {
                border: 2px dashed #ccc;
                border-radius: 8px;
                background-color: #f9f9f9;
            }
            QFrame:hover {
                border: 2px dashed #007bff;
                background-color: #f0f8ff;
            }
        """)
        
        self.setMinimumHeight(150)
        self.setAcceptDrops(True)
        
        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.setSpacing(10)
        
        # Icon
        icon_label = QLabel("📁")
        icon_label.setFont(QFont("Arial", 48))
        icon_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(icon_label)
        
        # Text
        text_label = QLabel("Drag & drop your video here\nor click to browse")
        text_label.setFont(QFont("Segoe UI", 11))
        text_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        text_label.setStyleSheet("color: #666;")
        layout.addWidget(text_label)
        
        # Browse button
        browse_btn = QPushButton("📂 Browse Files")
        browse_btn.setMaximumWidth(150)
        browse_btn.clicked.connect(self.browse_file)
        browse_btn.setStyleSheet("""
            QPushButton {
                background-color: #007bff;
                color: white;
                border: none;
                border-radius: 5px;
                padding: 8px 15px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #0056b3;
            }
        """)
        layout.addWidget(browse_btn, alignment=Qt.AlignmentFlag.AlignCenter)
        
        self.text_label = text_label
    
    def dragEnterEvent(self, event):
        if event.mimeData().hasUrls():
            event.acceptProposedAction()
    
    def dropEvent(self, event):
        files = [url.toLocalFile() for url in event.mimeData().urls()]
        if files:
            self.selected_file = files[0]
            self.update_display()
    
    def browse_file(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Select Video File", "",
            "Video Files (*.mp4 *.mov *.avi *.mkv);;All Files (*)"
        )
        if file_path:
            self.selected_file = file_path
            self.update_display()
    
    def update_display(self):
        if self.selected_file:
            filename = Path(self.selected_file).name
            size_mb = os.path.getsize(self.selected_file) / (1024 * 1024)
            self.text_label.setText(
                f"✓ Selected: {filename}\n({size_mb:.1f}MB)"
            )


class UploadWorker(QThread):
    """Background upload worker"""
    progress = Signal(int, str)
    finished = Signal(bool, str)
    
    def __init__(self, uploader_youtube, uploader_tiktok, params):
        super().__init__()
        self.youtube_uploader = uploader_youtube
        self.tiktok_uploader = uploader_tiktok
        self.params = params
    
    def run(self):
        try:
            is_short = self.params.get('is_short', False)
            video_file = self.params['video_file']
            title = self.params['title']
            description = self.params['description']
            tags = self.params['tags']
            
            # Upload to YouTube
            self.progress.emit(20, "Uploading to YouTube...")
            yt_video_id = self.youtube_uploader.upload_video(
                video_file=video_file,
                title=title,
                description=description,
                tags=tags,
                category_id='22',
                privacy_status=self.params.get('privacy_status', 'unlisted'),
                is_short=is_short
            )
            
            if yt_video_id:
                self.progress.emit(50, f"YouTube upload successful: {yt_video_id}")
            else:
                self.progress.emit(50, "YouTube upload completed with warnings")
            
            # Upload to TikTok if it's a Short
            if is_short:
                self.progress.emit(60, "Uploading to TikTok...")
                
                if self.tiktok_uploader.authenticated:
                    tiktok_video_id = self.tiktok_uploader.upload_video(
                        video_file=video_file,
                        title=title,
                        description=description,
                        hashtags=tags
                    )
                    
                    if tiktok_video_id:
                        self.progress.emit(100, "TikTok upload successful!")
                    else:
                        self.progress.emit(100, "TikTok upload completed (manual review may be needed)")
                else:
                    self.progress.emit(100, "TikTok: Not authenticated (skipped)")
            else:
                self.progress.emit(100, "Upload to YouTube completed")
            
            self.finished.emit(True, "Upload completed!")
            
        except Exception as e:
            self.finished.emit(False, f"Error: {str(e)}")


class ModernUploaderApp(QMainWindow):
    """Modern sidebar-based uploader UI"""
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("📱 YouTube & TikTok Uploader")
        self.setGeometry(100, 100, 1200, 700)
        
        self.youtube_uploader = None
        self.tiktok_uploader = None
        
        # Setup UI
        self.init_ui()
        self.init_uploaders()
        
        # Apply modern styling
        self.apply_styles()
    
    def init_uploaders(self):
        """Initialize uploaders with authentication"""
        try:
            self.youtube_uploader = YouTubeUploader()
            self.tiktok_uploader = TikTokUploader()
            
            if self.youtube_uploader.authenticated:
                self.status_label.setText("✅ YouTube: Authenticated")
            else:
                self.status_label.setText("⚠️ YouTube: Not authenticated")
            
            if self.tiktok_uploader.authenticated:
                self.tiktok_status_label.setText("✅ TikTok: Authenticated")
            else:
                self.tiktok_status_label.setText("⚠️ TikTok: Not authenticated")
                
        except Exception as e:
            self.status_label.setText(f"❌ Error: {str(e)}")
    
    def init_ui(self):
        """Initialize UI with sidebar"""
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        
        main_layout = QHBoxLayout(main_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # ===== SIDEBAR =====
        sidebar = QFrame()
        sidebar.setMaximumWidth(200)
        sidebar.setStyleSheet("""
            QFrame {
                background-color: #f8f9fa;
                border-right: 1px solid #e0e0e0;
            }
        """)
        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setContentsMargins(10, 20, 10, 20)
        sidebar_layout.setSpacing(5)
        
        # Logo
        logo = QLabel("▶️ Uploader")
        logo.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))
        logo.setStyleSheet("color: #007bff;")
        sidebar_layout.addWidget(logo)
        
        sidebar_layout.addSpacing(20)
        
        # Menu items
        upload_btn = SidebarButton("📤", "Upload")
        upload_btn.clicked.connect(self.show_upload_tab)
        sidebar_layout.addWidget(upload_btn)
        
        history_btn = SidebarButton("📊", "History")
        history_btn.clicked.connect(self.show_history_tab)
        sidebar_layout.addWidget(history_btn)
        
        settings_btn = SidebarButton("⚙️", "Settings")
        settings_btn.clicked.connect(self.show_settings_tab)
        sidebar_layout.addWidget(settings_btn)
        
        sidebar_layout.addStretch()
        
        # Footer
        logout_btn = QPushButton("🚪 Logout")
        logout_btn.setStyleSheet("""
            QPushButton {
                background-color: #dc3545;
                color: white;
                border: none;
                border-radius: 5px;
                padding: 8px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #c82333;
            }
        """)
        logout_btn.clicked.connect(self.logout)
        sidebar_layout.addWidget(logout_btn)
        
        main_layout.addWidget(sidebar)
        
        # ===== CONTENT AREA =====
        content = QWidget()
        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(20, 20, 20, 20)
        content_layout.setSpacing(15)
        
        # Header
        header = QLabel("📱 YouTube Shorts & TikTok Uploader")
        header.setFont(QFont("Segoe UI", 18, QFont.Weight.Bold))
        header.setStyleSheet("color: #333;")
        content_layout.addWidget(header)
        
        # Status info
        status_frame = QFrame()
        status_layout = QHBoxLayout(status_frame)
        status_layout.setContentsMargins(15, 10, 15, 10)
        status_layout.setSpacing(20)
        
        self.status_label = QLabel("🔄 Loading...")
        self.status_label.setFont(QFont("Segoe UI", 10))
        status_layout.addWidget(self.status_label)
        
        self.tiktok_status_label = QLabel("🔄 Loading...")
        self.tiktok_status_label.setFont(QFont("Segoe UI", 10))
        status_layout.addWidget(self.tiktok_status_label)
        
        status_layout.addStretch()
        
        status_frame.setStyleSheet("""
            QFrame {
                background-color: #f0f0f0;
                border-radius: 8px;
            }
        """)
        content_layout.addWidget(status_frame)
        
        # Tabs
        self.tabs = QTabWidget()
        self.init_upload_tab()
        self.init_history_tab()
        self.init_settings_tab()
        content_layout.addWidget(self.tabs)
        
        main_layout.addWidget(content, 1)
    
    def init_upload_tab(self):
        """Initialize upload tab"""
        upload_tab = QWidget()
        layout = QVBoxLayout(upload_tab)
        layout.setSpacing(15)
        
        # File selection
        layout.addWidget(QLabel("📁 Select Video File"))
        self.file_drop = FileDropZone()
        layout.addWidget(self.file_drop)
        
        # Video type selection
        layout.addWidget(QLabel("📺 Video Type"))
        type_frame = QFrame()
        type_layout = QHBoxLayout(type_frame)
        
        self.video_type_group = QButtonGroup()
        
        shorts_radio = QRadioButton("📱 YouTube Shorts (15-60 sec + TikTok)")
        shorts_radio.setChecked(True)
        shorts_radio.setFont(QFont("Segoe UI", 10))
        self.video_type_group.addButton(shorts_radio, 0)
        type_layout.addWidget(shorts_radio)
        
        normal_radio = QRadioButton("📺 Normal Video")
        normal_radio.setFont(QFont("Segoe UI", 10))
        self.video_type_group.addButton(normal_radio, 1)
        type_layout.addWidget(normal_radio)
        
        type_layout.addStretch()
        type_frame.setLayout(type_layout)
        layout.addWidget(type_frame)
        
        # Metadata
        layout.addWidget(QLabel("📝 Video Details"))
        
        self.title_input = QLineEdit()
        self.title_input.setPlaceholderText("Video Title (max 100 chars)")
        self.title_input.setMinimumHeight(35)
        layout.addWidget(self.title_input)
        
        self.description_input = QTextEdit()
        self.description_input.setPlaceholderText("Description (optional)")
        self.description_input.setMaximumHeight(80)
        layout.addWidget(self.description_input)
        
        self.tags_input = QLineEdit()
        self.tags_input.setPlaceholderText("Tags (comma separated)")
        self.tags_input.setMinimumHeight(35)
        layout.addWidget(self.tags_input)
        
        # Privacy
        layout.addWidget(QLabel("🔒 Privacy"))
        self.privacy_combo = QComboBox()
        self.privacy_combo.addItems(["unlisted", "private", "public"])
        self.privacy_combo.setMinimumHeight(35)
        layout.addWidget(self.privacy_combo)
        
        # Progress
        layout.addWidget(QLabel("⏳ Progress"))
        self.progress_bar = QProgressBar()
        self.progress_bar.setMinimumHeight(30)
        layout.addWidget(self.progress_bar)
        
        self.progress_label = QLabel("")
        self.progress_label.setFont(QFont("Segoe UI", 9))
        layout.addWidget(self.progress_label)
        
        # Upload button
        upload_frame = QFrame()
        upload_layout = QHBoxLayout(upload_frame)
        
        self.upload_btn = QPushButton("🚀 Upload to YouTube & TikTok")
        self.upload_btn.setMinimumHeight(40)
        self.upload_btn.setFont(QFont("Segoe UI", 11, QFont.Weight.Bold))
        self.upload_btn.setStyleSheet("""
            QPushButton {
                background-color: #28a745;
                color: white;
                border: none;
                border-radius: 8px;
            }
            QPushButton:hover {
                background-color: #218838;
            }
            QPushButton:pressed {
                background-color: #1e7e34;
            }
        """)
        self.upload_btn.clicked.connect(self.start_upload)
        upload_layout.addWidget(self.upload_btn)
        
        self.reset_btn = QPushButton("🔄 Reset")
        self.reset_btn.setMinimumHeight(40)
        self.reset_btn.setMinimumWidth(100)
        self.reset_btn.setFont(QFont("Segoe UI", 11, QFont.Weight.Bold))
        self.reset_btn.setStyleSheet("""
            QPushButton {
                background-color: #6c757d;
                color: white;
                border: none;
                border-radius: 8px;
            }
            QPushButton:hover {
                background-color: #5a6268;
            }
        """)
        self.reset_btn.clicked.connect(self.reset_form)
        upload_layout.addWidget(self.reset_btn)
        
        layout.addWidget(upload_frame)
        
        layout.addStretch()
        self.tabs.addTab(upload_tab, "📤 Upload")
    
    def init_history_tab(self):
        """Initialize history tab"""
        history_tab = QWidget()
        layout = QVBoxLayout(history_tab)
        
        layout.addWidget(QLabel("📊 Upload History"))
        
        self.history_list = QListWidget()
        self.history_list.addItem("No uploads yet")
        layout.addWidget(self.history_list)
        
        self.tabs.addTab(history_tab, "📊 History")
    
    def init_settings_tab(self):
        """Initialize settings tab"""
        settings_tab = QWidget()
        layout = QVBoxLayout(settings_tab)
        
        layout.addWidget(QLabel("⚙️ Settings"))
        
        # YouTube settings
        yt_frame = QGroupBox("YouTube")
        yt_layout = QVBoxLayout()
        
        self.yt_auth_btn = QPushButton("🔑 Re-authenticate YouTube")
        self.yt_auth_btn.clicked.connect(self.reauth_youtube)
        yt_layout.addWidget(self.yt_auth_btn)
        
        yt_frame.setLayout(yt_layout)
        layout.addWidget(yt_frame)
        
        # TikTok settings
        tiktok_frame = QGroupBox("TikTok")
        tiktok_layout = QVBoxLayout()
        
        self.tiktok_auth_btn = QPushButton("🔑 Setup TikTok Authentication")
        self.tiktok_auth_btn.clicked.connect(self.setup_tiktok)
        tiktok_layout.addWidget(self.tiktok_auth_btn)
        
        self.tiktok_logout_btn = QPushButton("🚪 Logout TikTok")
        self.tiktok_logout_btn.clicked.connect(self.logout_tiktok)
        tiktok_layout.addWidget(self.tiktok_logout_btn)
        
        tiktok_frame.setLayout(tiktok_layout)
        layout.addWidget(tiktok_frame)
        
        layout.addStretch()
        self.tabs.addTab(settings_tab, "⚙️ Settings")
    
    def show_upload_tab(self):
        self.tabs.setCurrentIndex(0)
    
    def show_history_tab(self):
        self.tabs.setCurrentIndex(1)
    
    def show_settings_tab(self):
        self.tabs.setCurrentIndex(2)
    
    def start_upload(self):
        """Start upload process"""
        if not self.file_drop.selected_file:
            QMessageBox.warning(self, "Error", "Please select a video file first")
            return
        
        if not self.title_input.text().strip():
            QMessageBox.warning(self, "Error", "Please enter a video title")
            return
        
        # Get upload parameters
        is_short = self.video_type_group.checkedId() == 0
        tags = [t.strip() for t in self.tags_input.text().split(',')]
        
        # Show warning for Shorts
        if is_short:
            reply = QMessageBox.question(
                self,
                "Upload to Both Platforms?",
                "This will upload to:\n"
                "✅ YouTube Shorts\n"
                "✅ TikTok\n\n"
                "Continue?",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
            )
            if reply == QMessageBox.StandardButton.No:
                return
        
        # Start upload worker
        params = {
            'video_file': self.file_drop.selected_file,
            'title': self.title_input.text(),
            'description': self.description_input.toPlainText(),
            'tags': tags,
            'privacy_status': self.privacy_combo.currentText(),
            'is_short': is_short
        }
        
        self.upload_worker = UploadWorker(
            self.youtube_uploader,
            self.tiktok_uploader,
            params
        )
        self.upload_worker.progress.connect(self.update_progress)
        self.upload_worker.finished.connect(self.upload_finished)
        
        self.upload_btn.setEnabled(False)
        self.upload_worker.start()
    
    def update_progress(self, value: int, text: str):
        """Update progress bar"""
        self.progress_bar.setValue(value)
        self.progress_label.setText(text)
    
    def upload_finished(self, success: bool, message: str):
        """Handle upload completion"""
        self.upload_btn.setEnabled(True)
        if success:
            QMessageBox.information(self, "Success", message)
            self.reset_form()
        else:
            QMessageBox.warning(self, "Error", message)
    
    def reset_form(self):
        """Reset form fields"""
        self.file_drop.selected_file = None
        self.file_drop.update_display()
        self.title_input.clear()
        self.description_input.clear()
        self.tags_input.clear()
        self.progress_bar.setValue(0)
        self.progress_label.setText("")
    
    def reauth_youtube(self):
        """Re-authenticate YouTube"""
        QMessageBox.information(self, "YouTube Auth", "Redirecting to YouTube login...")
        self.youtube_uploader.authenticate()
        self.status_label.setText("✅ YouTube: Re-authenticated")
    
    def setup_tiktok(self):
        """Setup TikTok authentication"""
        QMessageBox.information(
            self,
            "TikTok Setup",
            "To setup TikTok:\n\n"
            "1. Visit: https://www.tiktok.com/developer\n"
            "2. Create app and get credentials\n"
            "3. Save credentials file as: tiktok_credentials.json\n\n"
            "See TIKTOK_SETUP.md for detailed instructions"
        )
    
    def logout_tiktok(self):
        """Logout from TikTok"""
        if self.tiktok_uploader.logout():
            self.tiktok_status_label.setText("❌ TikTok: Logged out")
            QMessageBox.information(self, "Success", "TikTok credentials cleared")
    
    def logout(self):
        """Logout from all platforms"""
        reply = QMessageBox.question(
            self,
            "Logout",
            "Clear all authentication?\n\n"
            "You'll need to re-login next time.",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if reply == QMessageBox.StandardButton.Yes:
            if self.youtube_uploader:
                self.youtube_uploader.logout()
            if self.tiktok_uploader:
                self.tiktok_uploader.logout()
            
            self.status_label.setText("❌ YouTube: Logged out")
            self.tiktok_status_label.setText("❌ TikTok: Logged out")
            QMessageBox.information(self, "Success", "Logged out successfully")
    
    def apply_styles(self):
        """Apply modern stylesheet"""
        self.setStyleSheet("""
            QWidget {
                font-family: 'Segoe UI', 'Helvetica Neue', sans-serif;
            }
            QLineEdit, QTextEdit {
                border: 1px solid #ddd;
                border-radius: 5px;
                padding: 8px;
                background-color: white;
                selection-background-color: #007bff;
            }
            QLineEdit:focus, QTextEdit:focus {
                border: 2px solid #007bff;
            }
            QComboBox {
                border: 1px solid #ddd;
                border-radius: 5px;
                padding: 8px;
                background-color: white;
            }
            QGroupBox {
                border: 1px solid #ddd;
                border-radius: 5px;
                margin-top: 10px;
                padding-top: 10px;
                font-weight: bold;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 3px 0 3px;
            }
            QProgressBar {
                border: 1px solid #ddd;
                border-radius: 5px;
                text-align: center;
                background-color: #f0f0f0;
            }
            QProgressBar::chunk {
                background-color: #28a745;
                border-radius: 3px;
            }
        """)


def main():
    app = QApplication(sys.argv)
    window = ModernUploaderApp()
    window.show()
    sys.exit(app.exec())


if __name__ == '__main__':
    main()
