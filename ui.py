import tkinter as tk
from tkinter import filedialog, messagebox
from youtube_uploader import YouTubeUploader


class UploaderGUI(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title('YouTube Uploader')
        self.geometry('600x520')

        # Video file
        tk.Label(self, text='Video file:').pack(anchor='w', padx=10, pady=(10, 0))
        frame = tk.Frame(self)
        frame.pack(fill='x', padx=10)
        self.video_path_var = tk.StringVar()
        tk.Entry(frame, textvariable=self.video_path_var).pack(side='left', fill='x', expand=True)
        tk.Button(frame, text='Browse', command=self.browse_file).pack(side='left', padx=6)

        # Title
        tk.Label(self, text='Title:').pack(anchor='w', padx=10, pady=(10, 0))
        self.title_var = tk.StringVar()
        tk.Entry(self, textvariable=self.title_var).pack(fill='x', padx=10)

        # Description
        tk.Label(self, text='Description:').pack(anchor='w', padx=10, pady=(10, 0))
        self.description_text = tk.Text(self, height=6)
        self.description_text.pack(fill='both', padx=10)

        # Tags
        tk.Label(self, text='Tags (comma separated):').pack(anchor='w', padx=10, pady=(10, 0))
        self.tags_var = tk.StringVar()
        tk.Entry(self, textvariable=self.tags_var).pack(fill='x', padx=10)

        # Privacy
        tk.Label(self, text='Privacy:').pack(anchor='w', padx=10, pady=(10, 0))
        self.privacy_var = tk.StringVar(value='unlisted')
        privacy_frame = tk.Frame(self)
        privacy_frame.pack(anchor='w', padx=10)
        tk.Radiobutton(privacy_frame, text='Private', variable=self.privacy_var, value='private').pack(side='left')
        tk.Radiobutton(privacy_frame, text='Unlisted', variable=self.privacy_var, value='unlisted').pack(side='left')
        tk.Radiobutton(privacy_frame, text='Public', variable=self.privacy_var, value='public').pack(side='left')

        # Shorts checkbox
        self.shorts_var = tk.BooleanVar(value=False)
        shorts_check = tk.Checkbutton(self, text='📱 Upload as YouTube Shorts', variable=self.shorts_var)
        shorts_check.pack(anchor='w', padx=10, pady=(10, 0))
        
        # Shorts warning label
        self.shorts_warning = tk.Label(self, text='', fg='#ff9800', font=('Arial', 9))
        self.shorts_warning.pack(anchor='w', padx=20, pady=(0, 10))
        
        # Update warning when checkbox changes
        shorts_check.config(command=self.update_shorts_warning)

        # Upload button
        self.upload_btn = tk.Button(self, text='Upload', command=self.upload)
        self.upload_btn.pack(pady=12)

    def browse_file(self):
        path = filedialog.askopenfilename(filetypes=[('Video files', '*.mp4 *.mov *.mkv *.avi'), ('All files', '*.*')])
        if path:
            self.video_path_var.set(path)
    
    def update_shorts_warning(self):
        """Update warning message for Shorts"""
        if self.shorts_var.get():
            self.shorts_warning.config(
                text='⚠️  Shorts ต้อง: 15-60 วินาที + vertical (9:16)',
                fg='#ff9800'
            )
        else:
            self.shorts_warning.config(text='')

    def upload(self):
        video_file = self.video_path_var.get().strip()
        title = self.title_var.get().strip()
        description = self.description_text.get('1.0', 'end').strip()
        tags = [t.strip() for t in self.tags_var.get().split(',')] if self.tags_var.get().strip() else []
        privacy = self.privacy_var.get()
        is_short = self.shorts_var.get()

        if not video_file or not title:
            messagebox.showwarning('Missing', 'กรุณาระบุไฟล์วีดีโอและชื่อวีดีโอ')
            return
        
        # Warn if selecting Shorts
        if is_short:
            result = messagebox.askyesno(
                'Shorts Confirmation',
                '⚠️  Shorts ต้องตรงตามเกณฑ์:\n\n'
                '✓ ระยะเวลา: 15-60 วินาที\n'
                '✓ Aspect Ratio: Vertical (9:16)\n'
                '✓ ไม่เกิน 500MB\n\n'
                'ไฟล์นี้ตรงตามเกณฑ์ทั้งหมดใช่ไหม?'
            )
            if not result:
                return

        self.upload_btn.config(state='disabled')
        try:
            uploader = YouTubeUploader('credentials.json')
        except Exception as e:
            messagebox.showerror('Auth error', f'ไม่สามารถตรวจสอบสิทธิ์: {e}')
            self.upload_btn.config(state='normal')
            return

        video_id = uploader.upload_video(
            video_file=video_file,
            title=title,
            description=description,
            tags=tags,
            category_id='22',
            privacy_status=privacy,
            is_short=is_short
        )

        if video_id:
            messagebox.showinfo('Success', f'อัพโหลดสำเร็จ: https://youtu.be/{video_id}')
        else:
            messagebox.showerror('Failed', 'การอัพโหลดล้มเหลว ตรวจสอบคอนโซลสำหรับรายละเอียด')

        self.upload_btn.config(state='normal')


def run():
    app = UploaderGUI()
    app.mainloop()


if __name__ == '__main__':
    run()
