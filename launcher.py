#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Launcher cho Google Profile Manager
"""

import tkinter as tk
from tkinter import messagebox
import sys
import os

def check_requirements():
    """Kiểm tra requirements"""
    try:
        import selenium
        import requests
        return True
    except ImportError as e:
        messagebox.showerror("Thiếu thư viện", 
                           f"Vui lòng cài đặt requirements:\n\n"
                           f"pip install selenium requests\n\n"
                           f"Lỗi: {str(e)}")
        return False

def show_launcher():
    """Hiển thị launcher"""
    root = tk.Tk()
    root.title("🚀 Google Profile Manager Launcher")
    root.geometry("500x400")
    root.resizable(False, False)
    
    # Colors
    colors = {
        'primary': '#2196F3',
        'success': '#4CAF50',
        'dark': '#212121',
        'white': '#FFFFFF'
    }
    
    # Header
    header_frame = tk.Frame(root, bg=colors['primary'], height=100)
    header_frame.pack(fill='x')
    header_frame.pack_propagate(False)
    
    title_label = tk.Label(header_frame,
                          text="🚀 Google Profile Manager",
                          font=('Segoe UI', 20, 'bold'),
                          fg='white',
                          bg=colors['primary'])
    title_label.pack(expand=True)
    
    # Main content
    main_frame = tk.Frame(root, bg='white', padx=30, pady=30)
    main_frame.pack(fill='both', expand=True)
    
    # Description
    desc_text = """
🎯 Quản lý nhiều Chrome Profile dễ dàng

✨ Tính năng:
• Tạo và quản lý multiple Chrome profiles
• Mở Chrome với profile riêng biệt  
• Hỗ trợ headless và GUI mode
• Tự động tải ChromeDriver phù hợp
• Giao diện đẹp và dễ sử dụng

🚀 Chọn chế độ khởi động:
    """
    
    desc_label = tk.Label(main_frame,
                         text=desc_text,
                         font=('Segoe UI', 11),
                         fg=colors['dark'],
                         bg='white',
                         justify='left')
    desc_label.pack(pady=(0, 20))
    
    # Buttons
    button_frame = tk.Frame(main_frame, bg='white')
    button_frame.pack(fill='x')
    
    def launch_gui():
        root.destroy()
        try:
            from gui_profile_manager import ProfileManagerGUI
            app = ProfileManagerGUI()
            app.run()
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể khởi động GUI: {str(e)}")
    
    def launch_console():
        root.destroy()
        try:
            import main
            main.main()
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể khởi động console: {str(e)}")
    
    # GUI Button
    gui_btn = tk.Button(button_frame,
                       text="🖥️ Giao diện GUI",
                       font=('Segoe UI', 12, 'bold'),
                       bg=colors['primary'],
                       fg='white',
                       relief='flat',
                       padx=20,
                       pady=15,
                       command=launch_gui)
    gui_btn.pack(fill='x', pady=(0, 10))
    
    # Console Button
    console_btn = tk.Button(button_frame,
                           text="⌨️ Giao diện Console",
                           font=('Segoe UI', 12, 'bold'),
                           bg=colors['success'],
                           fg='white',
                           relief='flat',
                           padx=20,
                           pady=15,
                           command=launch_console)
    console_btn.pack(fill='x', pady=(0, 10))
    
    # Exit Button
    exit_btn = tk.Button(button_frame,
                        text="❌ Thoát",
                        font=('Segoe UI', 10),
                        bg='#F44336',
                        fg='white',
                        relief='flat',
                        padx=20,
                        pady=10,
                        command=root.quit)
    exit_btn.pack(fill='x')
    
    # Footer
    footer_label = tk.Label(main_frame,
                           text="Made with ❤️ for easy Chrome profile management",
                           font=('Segoe UI', 9),
                           fg='gray',
                           bg='white')
    footer_label.pack(side='bottom', pady=(20, 0))
    
    root.mainloop()

def main():
    """Main function"""
    if not check_requirements():
        return
    
    show_launcher()

if __name__ == "__main__":
    main()
