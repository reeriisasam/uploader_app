"""
YouTube Uploader - Enhanced Tkinter Desktop Application
A simpler alternative to uploader_app.py (PySide6) using only Tkinter
No additional dependencies beyond google-api-python-client
"""

import tkinter as tk
from tkinter import filedialog, messagebox, ttk, scrolledtext
import threading
import os
from pathlib import Path
from typing import Optional, Dict

from youtube_uploader import YouTubeUploader


class LoginWindow(tk.Toplevel):
    """Login dialog for Google authentication"""
    
    def __init__(self, parent):
        super().__init__(parent)
        self.title("YouTube Uploader - Login")
        self.geometry("450x300")
        self.resizable(False, False)
        self.result = False
        
        # Center window on parent
        self.transient(parent)
        self.grab_set()
        
        # Create frame
        main_frame = ttk.Frame(self, padding=30)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title = tk.Label(main_frame, text="🔐 Google Login Required", 
                        font=("Arial", 18, "bold"), fg='#333')
        title.pack(pady=(0, 20))
        
        # Description
        desc = tk.Label(main_frame, 
                       text="Please log in with your Google account to upload videos to YouTube.\n\n"
                            "Your credentials will be stored securely and used only for uploading.",
                       font=("Arial", 10), fg='#666', justify=tk.LEFT, wraplength=350)
        desc.pack(pady=20)
        
        # Login button
        login_btn = tk.Button(main_frame, text="🔑 Login with Google",
                             font=("Arial", 12, "bold"),
                             fg='white', bg='#4285F4',
                             padx=20, pady=12,
                             cursor='hand2',
                             command=self.on_login)
        login_btn.pack(fill=tk.X, pady=10)
        
        # Exit button
        exit_btn = tk.Button(main_frame, text="Exit",
                            font=("Arial", 11),
                            padx=20, pady=10,
                            cursor='hand2',
                            command=self.on_cancel)
        exit_btn.pack(fill=tk.X)
        
        # Wait for window
        self.wait_window()
    
    def on_login(self):
        """Handle login button click"""
        self.result = True
        self.destroy()
    
    def on_cancel(self):
        """Handle cancel button click"""
        self.result = False
        self.destroy()


class DragDropFrame(tk.Frame):
    """Custom frame with drag-and-drop support"""
    
    def __init__(self, master, on_file_selected, **kwargs):
        super().__init__(master, **kwargs)
        self.on_file_selected = on_file_selected
        self.selected_file = None
        
        # Register drag-drop
        self.register_drop_target()
        self.setup_ui()
    
    def register_drop_target(self):
        """Register drag-drop support"""
        try:
            # Try to enable drag-drop (requires tkinterdnd2)
            self.drop_target_register('DND_Files')
            self.dnd_bind('<<Drop>>', self.on_drop)
        except:
            # Fall back to no drag-drop (still have browse button)
            pass
    
    def on_drop(self, event):
        """Handle file drop"""
        files = self.parse_dnd_files(event.data)
        if files:
            file_path = files[0]
            if file_path.endswith(('.mp4', '.mov', '.avi', '.mkv', '.m4v')):
                self.selected_file = file_path
                self.on_file_selected(file_path)
                self.update_display()
            else:
                messagebox.showwarning("Invalid Format", 
                                      "Please select a valid video file (MP4, MOV, AVI, MKV)")
    
    def parse_dnd_files(self, data):
        """Parse file paths from drag-drop data"""
        try:
            files = self.tk.splitlist(data)
            return [f.replace('{', '').replace('}', '') for f in files]
        except:
            return []
    
    def setup_ui(self):
        """Setup UI components"""
        # Style
        self.config(bg='#f0f0f0', relief=tk.SUNKEN, bd=2)
        
        # Icon
        icon_label = tk.Label(self, text="🎬", font=("Arial", 48), bg='#f0f0f0')
        icon_label.pack(pady=10)
        
        # Title
        title = tk.Label(self, text="Drag and drop video here", font=("Arial", 12, "bold"), bg='#f0f0f0')
        title.pack()
        
        # Subtitle
        subtitle = tk.Label(self, text="or click to browse", font=("Arial", 10), fg='#666', bg='#f0f0f0')
        subtitle.pack()
        
        # File info
        self.file_info = tk.Label(self, text="No file selected", font=("Arial", 9), fg='#999', bg='#f0f0f0')
        self.file_info.pack(pady=10)
        
        # Browse button
        browse_btn = tk.Button(self, text="Browse Files", command=self.browse_file, 
                              bg='#1976d2', fg='white', padx=20, pady=8)
        browse_btn.pack(pady=10)
    
    def browse_file(self):
        """Open file dialog"""
        file_path = filedialog.askopenfilename(
            title="Select Video File",
            filetypes=[("Video Files", "*.mp4 *.mov *.avi *.mkv *.m4v"), ("All Files", "*.*")]
        )
        if file_path:
            self.selected_file = file_path
            self.on_file_selected(file_path)
            self.update_display()
    
    def update_display(self):
        """Update file info display"""
        if self.selected_file:
            file_name = Path(self.selected_file).name
            self.file_info.config(text=f"✓ {file_name}", fg='#4caf50', font=("Arial", 9, "bold"))
        else:
            self.file_info.config(text="No file selected", fg='#999', font=("Arial", 9))


class YouTubeUploaderTkinter(tk.Tk):
    """Main application window (Tkinter version)"""
    
    def __init__(self):
        super().__init__()
        self.title("YouTube Uploader")
        self.geometry("900x1000")
        self.minsize(700, 800)
        
        # Initialize variables
        self.uploader: Optional[YouTubeUploader] = None
        self.selected_file: Optional[str] = None
        self.is_uploading = False
        
        # Setup UI
        self.setup_ui()
        self.init_uploader()
    
    def setup_ui(self):
        """Setup main UI"""
        # Style configuration
        style = ttk.Style()
        style.theme_use('clam')
        
        # Main frame with scrollbar
        main_frame = ttk.Frame(self)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Top bar with header and buttons
        top_bar = ttk.Frame(main_frame)
        top_bar.pack(fill=tk.X, pady=(0, 20))
        
        # Header section
        header_frame = ttk.Frame(top_bar)
        header_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        title = tk.Label(header_frame, text="📱 YouTube Video Uploader", 
                        font=("Arial", 24, "bold"), fg='#333')
        title.pack(anchor='w')
        
        subtitle = tk.Label(header_frame, text="Upload videos to YouTube with support for Shorts",
                           font=("Arial", 10), fg='#666')
        subtitle.pack(anchor='w', pady=(5, 0))
        
        # Account info and buttons
        account_frame = ttk.Frame(top_bar)
        account_frame.pack(side=tk.RIGHT, fill=tk.Y, padx=(20, 0))
        
        self.account_label = tk.Label(account_frame, text="Not logged in",
                                     font=("Arial", 9), fg='#0066cc')
        self.account_label.pack()
        
        # Button frame
        btn_frame = ttk.Frame(account_frame)
        btn_frame.pack(pady=(10, 0))
        
        self.switch_btn = tk.Button(btn_frame, text="🔄 Switch Account",
                                   font=("Arial", 9),
                                   cursor='hand2',
                                   command=self.switch_account)
        self.switch_btn.pack(side=tk.LEFT, padx=5)
        self.switch_btn.pack_forget()  # Hide initially
        
        self.logout_btn = tk.Button(btn_frame, text="🚪 Logout",
                                   font=("Arial", 9),
                                   fg='white', bg='#f44336',
                                   cursor='hand2',
                                   command=self.logout)
        self.logout_btn.pack(side=tk.LEFT, padx=5)
        self.logout_btn.pack_forget()  # Hide initially
        
        # Create notebook for tabs (alternative to scroll)
        notebook = ttk.Notebook(main_frame)
        notebook.pack(fill=tk.BOTH, expand=True)
        
        # Tab 1: File & Type
        tab1 = ttk.Frame(notebook, padding=15)
        notebook.add(tab1, text="📁 File & Type")
        self.setup_file_tab(tab1)
        
        # Tab 2: Details
        tab2 = ttk.Frame(notebook, padding=15)
        notebook.add(tab2, text="📝 Details")
        self.setup_details_tab(tab2)
        
        # Tab 3: Privacy
        tab3 = ttk.Frame(notebook, padding=15)
        notebook.add(tab3, text="🔐 Privacy")
        self.setup_privacy_tab(tab3)
        
        # Tab 4: Progress
        tab4 = ttk.Frame(notebook, padding=15)
        notebook.add(tab4, text="📊 Progress")
        self.setup_progress_tab(tab4)
        
        # Action buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill=tk.X, pady=(20, 0))
        
        self.reset_btn = ttk.Button(button_frame, text="Reset", command=self.reset_form)
        self.reset_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        button_frame.pack_propagate(False)
        
        self.upload_btn = ttk.Button(button_frame, text="Upload to YouTube", command=self.start_upload)
        self.upload_btn.pack(side=tk.RIGHT, padx=(10, 0))
    
    def setup_file_tab(self, parent):
        """Setup file selection tab"""
        # File drop zone
        self.drop_frame = DragDropFrame(parent, self.on_file_selected, bg='#f0f0f0', height=150)
        self.drop_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 20))
        
        # Video type selection
        type_frame = ttk.LabelFrame(parent, text="Video Type", padding=15)
        type_frame.pack(fill=tk.X)
        
        self.video_type_var = tk.StringVar(value='normal')
        
        # Normal video
        normal_frame = ttk.Frame(type_frame)
        normal_frame.pack(fill=tk.X, pady=8)
        ttk.Radiobutton(normal_frame, text="📺 Normal Video (any resolution, any length)",
                       variable=self.video_type_var, value='normal').pack(anchor='w')
        
        # Shorts
        shorts_frame = ttk.Frame(type_frame)
        shorts_frame.pack(fill=tk.X, pady=8)
        ttk.Radiobutton(shorts_frame, text="📱 YouTube Shorts (15-60 seconds, vertical 9:16)",
                       variable=self.video_type_var, value='short').pack(anchor='w')
    
    def setup_details_tab(self, parent):
        """Setup video details tab"""
        # Title
        ttk.Label(parent, text="Video Title *", font=("Arial", 10, "bold")).pack(anchor='w', pady=(0, 5))
        self.title_entry = ttk.Entry(parent, width=50)
        self.title_entry.pack(fill=tk.X, pady=(0, 15))
        
        # Description
        ttk.Label(parent, text="Description", font=("Arial", 10, "bold")).pack(anchor='w', pady=(0, 5))
        self.description_text = scrolledtext.ScrolledText(parent, height=8, wrap=tk.WORD)
        self.description_text.pack(fill=tk.BOTH, expand=True, pady=(0, 15))
        
        # Tags
        ttk.Label(parent, text="Tags (comma-separated)", font=("Arial", 10, "bold")).pack(anchor='w', pady=(0, 5))
        self.tags_entry = ttk.Entry(parent, width=50)
        self.tags_entry.pack(fill=tk.X, pady=(0, 10))
        ttk.Label(parent, text="Example: python, tutorial, coding", font=("Arial", 9), fg='#666').pack(anchor='w')
        
        # Tags preview
        ttk.Label(parent, text="Tags Preview:", font=("Arial", 9, "bold")).pack(anchor='w', pady=(15, 5))
        self.tags_preview = tk.Label(parent, text="", wraplength=400, justify=tk.LEFT, fg='#1976d2')
        self.tags_preview.pack(anchor='w')
        
        self.tags_entry.bind('<KeyRelease>', self.update_tags_preview)
    
    def setup_privacy_tab(self, parent):
        """Setup privacy settings tab"""
        privacy_frame = ttk.LabelFrame(parent, text="Visibility", padding=15)
        privacy_frame.pack(fill=tk.X)
        
        self.privacy_var = tk.StringVar(value='unlisted')
        
        options = [
            ('🔒 Private - Only you can view', 'private'),
            ('🔗 Unlisted - Anyone with link can view', 'unlisted'),
            ('🌐 Public - Anyone can find and view', 'public')
        ]
        
        for text, value in options:
            ttk.Radiobutton(privacy_frame, text=text, variable=self.privacy_var, value=value).pack(anchor='w', pady=10)
        
        # Info box
        info_frame = ttk.Frame(parent)
        info_frame.pack(fill=tk.X, pady=(20, 0))
        
        info_text = tk.Label(info_frame, text=
            "💡 Tips:\n"
            "• Start with 'Unlisted' to test before going public\n"
            "• Shorts are better discovered when set to 'Public'\n"
            "• You can always change visibility later in YouTube Studio",
            justify=tk.LEFT, fg='#666', font=("Arial", 9))
        info_text.pack(anchor='w')
    
    def setup_progress_tab(self, parent):
        """Setup progress/status tab"""
        # Progress bar
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(parent, variable=self.progress_var, maximum=100, length=400)
        self.progress_bar.pack(fill=tk.X, pady=(0, 10))
        
        # Status text
        self.status_label = tk.Label(parent, text="Ready to upload", font=("Arial", 10), fg='#666')
        self.status_label.pack(anchor='w')
        
        # Progress percentage
        self.percent_label = tk.Label(parent, text="0%", font=("Arial", 12, "bold"), fg='#1976d2')
        self.percent_label.pack(anchor='w', pady=(0, 20))
        
        # Result message
        result_frame = ttk.Frame(parent)
        result_frame.pack(fill=tk.BOTH, expand=True, pady=(20, 0))
        
        self.result_label = tk.Label(result_frame, text="", wraplength=400, justify=tk.LEFT, 
                                    font=("Arial", 10), fg='#4caf50')
        self.result_label.pack(anchor='w', fill=tk.BOTH, expand=True)
    
    def on_file_selected(self, file_path: str):
        """Handle file selection"""
        self.selected_file = file_path
        print(f"File selected: {file_path}")
    
    def update_tags_preview(self, event=None):
        """Update tags preview"""
        tags_text = self.tags_entry.get()
        if tags_text:
            tags = [tag.strip() for tag in tags_text.split(',') if tag.strip()]
            preview = ', '.join(f"#{tag}" for tag in tags)
            self.tags_preview.config(text=preview)
        else:
            self.tags_preview.config(text="")
    
    def init_uploader(self):
        """Initialize YouTube uploader with login dialog"""
        try:
            if not os.path.exists('credentials.json'):
                messagebox.showwarning("Credentials Not Found",
                    "credentials.json not found.\n\n"
                    "Please follow the setup instructions in README.md to create OAuth credentials.")
                self.quit()
                return
            
            # Show login dialog
            login = LoginWindow(self)
            if not login.result:
                messagebox.showinfo("Login Cancelled", "Application will exit.")
                self.quit()
                return
            
            # Create uploader instance
            self.uploader = YouTubeUploader('credentials.json')
            
            # Update account info
            self.update_account_info()
            
            # Show logout and switch buttons
            self.logout_btn.pack(side=tk.LEFT, padx=5)
            self.switch_btn.pack(side=tk.LEFT, padx=5)
            
            messagebox.showinfo("Success", "✓ Authentication successful!")
        except Exception as e:
            messagebox.showerror("Authentication Error",
                f"Failed to authenticate with YouTube:\n{str(e)}\n\n"
                "Please check your credentials.json file.")
    
    def update_account_info(self):
        """Update account info display"""
        try:
            if self.uploader and hasattr(self.uploader, 'youtube'):
                request = self.uploader.youtube.channels().list(
                    part='snippet',
                    mine=True
                )
                response = request.execute()
                if response['items']:
                    channel = response['items'][0]
                    title = channel['snippet']['title']
                    self.account_label.config(text=f"✓ Logged in as: {title}", fg='#0066cc')
                    return
        except:
            pass
        
        self.account_label.config(text="✓ Logged in", fg='#0066cc')
    
    def logout(self):
        """Logout and clear authentication"""
        if messagebox.askyesno("Confirm Logout",
            "Are you sure you want to logout?\n\n"
            "You will need to login again to upload videos."):
            
            # Remove token file
            if os.path.exists('token.pickle'):
                os.remove('token.pickle')
            
            # Clear uploader
            self.uploader = None
            
            # Update UI
            self.account_label.config(text="Not logged in", fg='#999')
            self.logout_btn.pack_forget()
            self.switch_btn.pack_forget()
            
            messagebox.showinfo("Logged Out", "You have been logged out successfully.")
            
            # Re-initialize
            self.init_uploader()
    
    def switch_account(self):
        """Switch to a different Google account"""
        if messagebox.askyesno("Switch Account",
            "This will log you out and allow you to login with a different Google account.\n\n"
            "Continue?"):
            self.logout()
    
    def start_upload(self):
        """Start upload in background thread"""
        # Validation
        if not self.selected_file:
            messagebox.showwarning("Missing File", "Please select a video file.")
            return
        
        title = self.title_entry.get().strip()
        if not title:
            messagebox.showwarning("Missing Title", "Please enter a video title.")
            return
        
        if not self.uploader:
            messagebox.showerror("Not Authenticated",
                "YouTube authentication failed. Please check your credentials.")
            return
        
        # Warn if selecting Shorts
        if self.video_type_var.get() == 'short':
            # Validate Shorts requirements
            is_valid, message, properties = self.uploader.validate_shorts_requirements(
                self.selected_file
            )
            
            # Build detailed message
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
                "✓ File size: < 500MB\n"
            )
            
            if details:
                warning_msg += f"\nYour video:\n" + "\n".join(details)
            
            warning_msg += "\n\nProceed with upload?"
            
            result = messagebox.askyesno('Shorts Requirements Check', warning_msg)
            if not result:
                return
        
        # Warn if Shorts
        if self.video_type_var.get() == 'short':
            result = messagebox.askokcancel("Shorts Requirements",
                "⚠️ YouTube Shorts Requirements Check:\n\n"
                "✓ Duration: 15-60 seconds?\n"
                "✓ Aspect Ratio: Vertical (9:16)?\n\n"
                "YouTube will review and may reject if:\n"
                "• Video is too long or too short\n"
                "• Video is not vertical (landscape)\n\n"
                "Continue upload?")
            if not result:
                return
        
        # Start upload in background
        self.is_uploading = True
        self.upload_btn.config(state='disabled')
        self.reset_btn.config(state='disabled')
        
        upload_thread = threading.Thread(target=self.upload_video_background)
        upload_thread.daemon = True
        upload_thread.start()
    
    def upload_video_background(self):
        """Upload video in background thread"""
        try:
            # Simulate progress
            for progress in [10, 25, 40, 60, 80, 95]:
                self.progress_var.set(progress)
                self.percent_label.config(text=f"{progress}%")
                self.status_label.config(text=f"Uploading... {progress}%")
                self.update_idletasks()
                threading.Event().wait(0.3)
            
            # Get form data
            title = self.title_entry.get().strip()
            description = self.description_text.get("1.0", tk.END).strip()
            tags_text = self.tags_entry.get()
            tags = [tag.strip() for tag in tags_text.split(',')] if tags_text else []
            
            # Determine upload type
            video_type = self.video_type_var.get()
            is_short = (video_type == 'short')
            
            # Log upload type for debugging
            upload_type_label = "📱 YouTube Shorts" if is_short else "📺 Normal Video"
            print(f"Starting upload: {upload_type_label}")
            
            # Call upload with correct type
            video_id = self.uploader.upload_video(
                video_file=self.selected_file,
                title=title,
                description=description,
                tags=tags,
                category_id='22',
                privacy_status=self.privacy_var.get(),
                is_short=is_short  # True for Shorts, False for Normal Video
            )
            
            # Update progress to 100%
            self.progress_var.set(100)
            self.percent_label.config(text="100%")
            self.status_label.config(text="Upload completed!")
            
            if video_id:
                result_text = f"✓ Video uploaded successfully!\n\nVideo ID: {video_id}\nWatch: https://youtu.be/{video_id}"
                self.result_label.config(text=result_text, fg='#4caf50')
                messagebox.showinfo("Success", result_text)
            else:
                error_msg = "Upload failed. Please check the console for details."
                self.result_label.config(text=f"✗ {error_msg}", fg='#f44336')
                messagebox.showerror("Failed", error_msg)
        
        except Exception as e:
            self.progress_var.set(0)
            self.percent_label.config(text="0%")
            self.status_label.config(text="Upload failed")
            error_msg = str(e)
            self.result_label.config(text=f"✗ Error: {error_msg}", fg='#f44336')
            messagebox.showerror("Upload Error", f"Error: {error_msg}")
        
        finally:
            self.is_uploading = False
            self.upload_btn.config(state='normal')
            self.reset_btn.config(state='normal')
    
    def reset_form(self):
        """Reset all form fields"""
        self.drop_frame.selected_file = None
        self.drop_frame.update_display()
        self.title_entry.delete(0, tk.END)
        self.description_text.delete("1.0", tk.END)
        self.tags_entry.delete(0, tk.END)
        self.tags_preview.config(text="")
        self.video_type_var.set('normal')
        self.privacy_var.set('unlisted')
        self.progress_var.set(0)
        self.percent_label.config(text="0%")
        self.status_label.config(text="Ready to upload")
        self.result_label.config(text="")


def main():
    """Entry point"""
    app = YouTubeUploaderTkinter()
    app.mainloop()


if __name__ == '__main__':
    main()
