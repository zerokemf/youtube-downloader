#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import subprocess
import sys
import os

class YouTubeDownloader:
    def __init__(self, root):
        self.root = root
        self.root.title("YouTube 下載器")
        self.root.geometry("600x250")
        self.root.resizable(False, False)
        
        # 網址輸入
        tk.Label(root, text="YouTube 網址：").pack(pady=(20, 5))
        self.url_entry = tk.Entry(root, width=60)
        self.url_entry.pack(pady=5)
        
        # 下載路徑
        tk.Label(root, text="下載路徑：").pack(pady=(15, 5))
        path_frame = tk.Frame(root)
        path_frame.pack(pady=5)
        
        self.path_entry = tk.Entry(path_frame, width=45)
        self.path_entry.pack(side=tk.LEFT, padx=(0, 5))
        self.path_entry.insert(0, os.path.expanduser("~\\Downloads"))
        
        tk.Button(path_frame, text="選擇資料夾", command=self.select_folder).pack(side=tk.LEFT)
        
        # 下載按鈕
        self.download_btn = tk.Button(root, text="⬇️ 下載影片", command=self.download, 
                                       font=("Arial", 12, "bold"), bg="#FF0000", fg="white",
                                       width=20, height=2)
        self.download_btn.pack(pady=25)
        
        # 狀態顯示
        self.status_label = tk.Label(root, text="", fg="gray")
        self.status_label.pack()
        
    def select_folder(self):
        folder = filedialog.askdirectory()
        if folder:
            self.path_entry.delete(0, tk.END)
            self.path_entry.insert(0, folder)
    
    def download(self):
        url = self.url_entry.get().strip()
        download_path = self.path_entry.get().strip()
        
        if not url:
            messagebox.showerror("錯誤", "請輸入 YouTube 網址！")
            return
        
        if not download_path:
            messagebox.showerror("錯誤", "請選擇下載路徑！")
            return
        
        self.download_btn.config(state=tk.DISABLED, text="下載中...")
        self.status_label.config(text="正在下載，請稍候...")
        self.root.update()
        
        try:
            # 取得 yt-dlp.exe 的路徑（與此腳本同一目錄）
            if getattr(sys, 'frozen', False):
                # 打包後的 exe
                exe_dir = os.path.dirname(sys.executable)
            else:
                # 開發時
                exe_dir = os.path.dirname(os.path.abspath(__file__))
            
            yt_dlp_path = os.path.join(exe_dir, "yt-dlp.exe")
            
            if not os.path.exists(yt_dlp_path):
                messagebox.showerror("錯誤", "找不到 yt-dlp.exe！請確保與此程式同一資料夾。")
                self.download_btn.config(state=tk.NORMAL, text="⬇️ 下載影片")
                self.status_label.config(text="")
                return
            
            # 下載指令 - 最高畫質 + ffmpeg 合併 + 單一 MP4
            # ffmpeg 必須與程式同一目錄
            ffmpeg_path = os.path.join(exe_dir, "ffmpeg.exe")
            
            cmd = [
                yt_dlp_path,
                "-f", "bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best",
                "--merge-output-format", "mp4",
                "--ffmpeg-location", exe_dir,
                "-o", os.path.join(download_path, "%(title)s.%(ext)s"),
                url
            ]
            
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode == 0:
                messagebox.showinfo("成功", "影片下載完成！")
                self.status_label.config(text="✓ 下載完成")
            else:
                messagebox.showerror("錯誤", f"下載失敗：\n{result.stderr}")
                self.status_label.config(text="✗ 下載失敗")
                
        except Exception as e:
            messagebox.showerror("錯誤", f"發生錯誤：{str(e)}")
            self.status_label.config(text="✗ 發生錯誤")
        
        self.download_btn.config(state=tk.NORMAL, text="⬇️ 下載影片")

if __name__ == "__main__":
    root = tk.Tk()
    app = YouTubeDownloader(root)
    root.mainloop()
