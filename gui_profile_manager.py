#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
GUI cho Google Profile Manager
Giao diện đẹp và dễ sử dụng
"""

import tkinter as tk
from tkinter import ttk, messagebox, simpledialog, filedialog
import threading
import time
import os
from google_profile_manager import GoogleProfileManager

class ProfileManagerGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("🚀 Google Profile Manager")
        self.root.geometry("900x700")
        self.root.resizable(True, True)
        
        # Đảm bảo cửa sổ hiển thị ở giữa màn hình
        self.center_window()
        
        # Đưa cửa sổ lên trên cùng
        self.root.lift()
        self.root.attributes('-topmost', True)
        self.root.after_idle(lambda: self.root.attributes('-topmost', False))
        
        # Focus vào cửa sổ
        self.root.focus_force()
        
        # Cấu hình style
        self.setup_styles()
        
        # Khởi tạo manager
        self.manager = GoogleProfileManager()
        self.profiles = {}
        self.active_profiles = []
        
        # Tạo giao diện
        self.create_widgets()
        
        # Load profiles hiện có
        self.refresh_profiles()
        
        # Auto refresh mỗi 3 giây
        self.auto_refresh()
    
    def center_window(self):
        """Đặt cửa sổ ở giữa màn hình"""
        self.root.update_idletasks()
        
        # Lấy kích thước cửa sổ
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        
        # Lấy kích thước màn hình
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        
        # Tính toán vị trí giữa màn hình
        x = (screen_width - width) // 2
        y = (screen_height - height) // 2
        
        # Đặt vị trí cửa sổ
        self.root.geometry(f"{width}x{height}+{x}+{y}")
    
    def setup_styles(self):
        """Thiết lập style cho giao diện"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Màu sắc chính
        self.colors = {
            'primary': '#2196F3',
            'success': '#4CAF50', 
            'warning': '#FF9800',
            'danger': '#F44336',
            'dark': '#212121',
            'light': '#F5F5F5',
            'white': '#FFFFFF'
        }
        
        # Style cho buttons
        style.configure('Primary.TButton',
                       background=self.colors['primary'],
                       foreground='white',
                       font=('Segoe UI', 10, 'bold'),
                       padding=(20, 10))
        
        style.configure('Success.TButton',
                       background=self.colors['success'],
                       foreground='white',
                       font=('Segoe UI', 10, 'bold'),
                       padding=(15, 8))
        
        style.configure('Warning.TButton',
                       background=self.colors['warning'],
                       foreground='white',
                       font=('Segoe UI', 10, 'bold'),
                       padding=(15, 8))
        
        style.configure('Danger.TButton',
                       background=self.colors['danger'],
                       foreground='white',
                       font=('Segoe UI', 10, 'bold'),
                       padding=(15, 8))
        
        # Style cho treeview
        style.configure('Custom.Treeview',
                       background='white',
                       foreground='black',
                       rowheight=35,
                       fieldbackground='white',
                       font=('Segoe UI', 10))
        
        style.configure('Custom.Treeview.Heading',
                       background=self.colors['primary'],
                       foreground='white',
                       font=('Segoe UI', 11, 'bold'))
    
    def create_widgets(self):
        """Tạo các widget cho giao diện"""
        # Header
        self.create_header()
        
        # Main content
        self.create_main_content()
        
        # Footer với status
        self.create_footer()
    
    def create_header(self):
        """Tạo header với title và logo"""
        header_frame = tk.Frame(self.root, bg=self.colors['primary'], height=80)
        header_frame.pack(fill='x', padx=0, pady=0)
        header_frame.pack_propagate(False)
        
        # Title
        title_label = tk.Label(header_frame,
                              text="🚀 Google Profile Manager",
                              font=('Segoe UI', 24, 'bold'),
                              fg='white',
                              bg=self.colors['primary'])
        title_label.pack(expand=True)
        
        subtitle_label = tk.Label(header_frame,
                                 text="Quản lý nhiều Chrome Profile dễ dàng",
                                 font=('Segoe UI', 12),
                                 fg='white',
                                 bg=self.colors['primary'])
        subtitle_label.pack()
    
    def create_main_content(self):
        """Tạo nội dung chính"""
        # Main frame
        main_frame = tk.Frame(self.root, bg='white')
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Left panel - Controls
        self.create_control_panel(main_frame)
        
        # Right panel - Profile list
        self.create_profile_panel(main_frame)
    
    def create_control_panel(self, parent):
        """Tạo panel điều khiển"""
        control_frame = tk.LabelFrame(parent,
                                     text="🎮 Điều khiển",
                                     font=('Segoe UI', 12, 'bold'),
                                     fg=self.colors['dark'],
                                     bg='white',
                                     padx=15,
                                     pady=15)
        control_frame.pack(side='left', fill='y', padx=(0, 10))
        
        # Create profile section
        create_section = tk.LabelFrame(control_frame,
                                      text="➕ Tạo Profile Mới",
                                      font=('Segoe UI', 11, 'bold'),
                                      fg=self.colors['success'],
                                      bg='white',
                                      padx=10,
                                      pady=10)
        create_section.pack(fill='x', pady=(0, 15))
        
        tk.Label(create_section, text="Tên Profile:", 
                font=('Segoe UI', 10), bg='white').pack(anchor='w')
        self.profile_name_entry = tk.Entry(create_section,
                                          font=('Segoe UI', 10),
                                          width=25)
        self.profile_name_entry.pack(fill='x', pady=(5, 10))
        
        ttk.Button(create_section,
                  text="🔥 Tạo Profile",
                  style='Success.TButton',
                  command=self.create_profile).pack(fill='x')
        
        # Control buttons section
        control_section = tk.LabelFrame(control_frame,
                                       text="🎯 Thao tác",
                                       font=('Segoe UI', 11, 'bold'),
                                       fg=self.colors['primary'],
                                       bg='white',
                                       padx=10,
                                       pady=10)
        control_section.pack(fill='x', pady=(0, 15))
        
        # Buttons đơn giản - chỉ GUI mode
        buttons = [
            ("🚀 Mở Profile", 'Success.TButton', self.open_profile),
            ("⏹️ Đóng Profile", 'Warning.TButton', self.close_profile),
            ("🗑️ Xóa Profile", 'Danger.TButton', self.delete_profile),
            ("🧹 Dọn dẹp thư mục", 'Warning.TButton', self.cleanup_directories),
            ("🔄 Refresh", 'Primary.TButton', self.refresh_profiles),
        ]
        
        for text, style, command in buttons:
            ttk.Button(control_section,
                      text=text,
                      style=style,
                      command=command).pack(fill='x', pady=2)
        
        # Settings section
        settings_section = tk.LabelFrame(control_frame,
                                        text="⚙️ Cài đặt",
                                        font=('Segoe UI', 11, 'bold'),
                                        fg=self.colors['dark'],
                                        bg='white',
                                        padx=10,
                                        pady=10)
        settings_section.pack(fill='x')
        
        # Chrome options - chỉ GUI mode
        info_label = tk.Label(settings_section,
                             text="🌐 Chrome luôn chạy ở chế độ GUI (hiển thị cửa sổ)",
                             font=('Segoe UI', 10, 'bold'),
                             fg=self.colors['success'],
                             bg='white')
        info_label.pack(anchor='w')
        
        help_label = tk.Label(settings_section,
                             text="   ℹ️ Chrome sẽ hiển thị cửa sổ bình thường",
                             font=('Segoe UI', 9),
                             fg='gray',
                             bg='white')
        help_label.pack(anchor='w')
        
        # Auto refresh
        self.auto_refresh_var = tk.BooleanVar(value=True)
        tk.Checkbutton(settings_section,
                      text="🔄 Auto Refresh",
                      variable=self.auto_refresh_var,
                      font=('Segoe UI', 10),
                      bg='white').pack(anchor='w')
    
    def create_profile_panel(self, parent):
        """Tạo panel danh sách profiles"""
        profile_frame = tk.LabelFrame(parent,
                                     text="📋 Danh sách Profiles",
                                     font=('Segoe UI', 12, 'bold'),
                                     fg=self.colors['dark'],
                                     bg='white',
                                     padx=15,
                                     pady=15)
        profile_frame.pack(side='right', fill='both', expand=True)
        
        # Treeview với scrollbar
        tree_frame = tk.Frame(profile_frame, bg='white')
        tree_frame.pack(fill='both', expand=True)
        
        # Treeview
        columns = ('Name', 'Status', 'Directory', 'Actions')
        self.tree = ttk.Treeview(tree_frame,
                                columns=columns,
                                show='headings',
                                style='Custom.Treeview',
                                height=15)
        
        # Column headings
        self.tree.heading('Name', text='📝 Tên Profile', anchor='w')
        self.tree.heading('Status', text='📊 Trạng thái', anchor='center')
        self.tree.heading('Directory', text='📁 Thư mục', anchor='w')
        self.tree.heading('Actions', text='⚡ Thao tác', anchor='center')
        
        # Column widths
        self.tree.column('Name', width=150, anchor='w')
        self.tree.column('Status', width=100, anchor='center')
        self.tree.column('Directory', width=200, anchor='w')
        self.tree.column('Actions', width=100, anchor='center')
        
        # Scrollbars
        v_scrollbar = ttk.Scrollbar(tree_frame, orient='vertical', command=self.tree.yview)
        h_scrollbar = ttk.Scrollbar(tree_frame, orient='horizontal', command=self.tree.xview)
        
        self.tree.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
        
        # Pack treeview and scrollbars
        self.tree.pack(side='left', fill='both', expand=True)
        v_scrollbar.pack(side='right', fill='y')
        h_scrollbar.pack(side='bottom', fill='x')
        
        # Bind double click
        self.tree.bind('<Double-1>', self.on_profile_double_click)
        
        # Info panel
        self.create_info_panel(profile_frame)
    
    def create_info_panel(self, parent):
        """Tạo panel thông tin"""
        info_frame = tk.LabelFrame(parent,
                                  text="ℹ️ Thông tin",
                                  font=('Segoe UI', 11, 'bold'),
                                  fg=self.colors['primary'],
                                  bg='white',
                                  padx=10,
                                  pady=10)
        info_frame.pack(fill='x', pady=(10, 0))
        
        self.info_text = tk.Text(info_frame,
                                height=4,
                                font=('Segoe UI', 9),
                                bg=self.colors['light'],
                                wrap='word',
                                state='disabled')
        self.info_text.pack(fill='x')
        
        # Update info
        self.update_info("🎉 Google Profile Manager đã sẵn sàng! Tạo profile mới hoặc quản lý profiles hiện có.")
    
    def create_footer(self):
        """Tạo footer với status"""
        footer_frame = tk.Frame(self.root, bg=self.colors['dark'], height=40)
        footer_frame.pack(fill='x', side='bottom')
        footer_frame.pack_propagate(False)
        
        self.status_label = tk.Label(footer_frame,
                                    text="✅ Sẵn sàng",
                                    font=('Segoe UI', 10),
                                    fg='white',
                                    bg=self.colors['dark'])
        self.status_label.pack(side='left', padx=10, expand=True, anchor='w')
        
        # Chrome version info
        try:
            chrome_version = self.manager._get_chrome_version()
            version_text = f"🌐 Chrome {chrome_version}" if chrome_version else "🌐 Chrome không xác định"
        except:
            version_text = "🌐 Chrome không xác định"
            
        version_label = tk.Label(footer_frame,
                               text=version_text,
                               font=('Segoe UI', 10),
                               fg='white',
                               bg=self.colors['dark'])
        version_label.pack(side='right', padx=10)
    
    def update_status(self, message, color='white'):
        """Cập nhật status"""
        self.status_label.config(text=message, fg=color)
        self.root.update_idletasks()
    
    def update_info(self, message):
        """Cập nhật thông tin"""
        self.info_text.config(state='normal')
        self.info_text.delete(1.0, tk.END)
        self.info_text.insert(1.0, message)
        self.info_text.config(state='disabled')
    
    def create_profile(self):
        """Tạo profile mới"""
        profile_name = self.profile_name_entry.get().strip()
        
        if not profile_name:
            messagebox.showerror("Lỗi", "Vui lòng nhập tên profile!")
            return
        
        if profile_name in self.profiles:
            messagebox.showerror("Lỗi", f"Profile '{profile_name}' đã tồn tại!")
            return
        
        # Tạo profile trong thread riêng
        def create_thread():
            try:
                self.update_status("🔄 Đang tạo profile...", 'yellow')
                
                user_data_dir = f"chrome_profiles/{profile_name}"
                success = self.manager.create_profile(profile_name, user_data_dir)
                
                if success:
                    self.update_status("✅ Tạo profile thành công!", 'lightgreen')
                    self.update_info(f"✅ Profile '{profile_name}' đã được tạo thành công!\n📁 Thư mục: {user_data_dir}")
                    self.profile_name_entry.delete(0, tk.END)
                    self.refresh_profiles()
                else:
                    self.update_status("❌ Tạo profile thất bại!", 'red')
                    messagebox.showerror("Lỗi", "Không thể tạo profile!")
                    
            except Exception as e:
                self.update_status("❌ Lỗi tạo profile!", 'red')
                messagebox.showerror("Lỗi", f"Lỗi khi tạo profile: {str(e)}")
        
        threading.Thread(target=create_thread, daemon=True).start()
    
    def open_profile(self):
        """Mở profile ở chế độ GUI (hiển thị cửa sổ Chrome)"""
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Cảnh báo", "Vui lòng chọn profile để mở!")
            return
        
        item = self.tree.item(selected[0])
        profile_name = item['values'][0]
        
        if profile_name in self.active_profiles:
            messagebox.showinfo("Thông báo", f"Profile '{profile_name}' đã được mở!")
            return
        
        # Mở profile trong thread riêng
        def open_thread():
            try:
                self.update_status(f"🌐 Đang mở profile với cửa sổ Chrome...", 'yellow')
                
                # Luôn sử dụng GUI mode (headless=False)
                success = self.manager.open_profile(profile_name, headless=False)
                
                if success:
                    self.update_status("✅ Profile đã mở thành công!", 'lightgreen')
                    self.update_info(f"🌐 Profile '{profile_name}' đã mở với cửa sổ Chrome!\n• Kiểm tra taskbar để tìm icon Chrome\n• Nhấn Alt+Tab nếu không thấy cửa sổ\n• Chrome window đã được maximize")
                    self.refresh_profiles()
                else:
                    self.update_status("❌ Mở profile thất bại!", 'red')
                    messagebox.showerror("Lỗi", "Không thể mở profile!")
                    
            except Exception as e:
                self.update_status("❌ Lỗi mở profile!", 'red')
                messagebox.showerror("Lỗi", f"Lỗi khi mở profile: {str(e)}")
        
        threading.Thread(target=open_thread, daemon=True).start()
    
    def cleanup_directories(self):
        """Dọn dẹp tất cả thư mục chrome_profiles không còn profile"""
        # Xác nhận trước khi xóa
        result = messagebox.askyesno(
            "Xác nhận dọn dẹp", 
            "🧹 Bạn có chắc muốn dọn dẹp thư mục profiles?\n\n"
            "✅ Điều này sẽ:\n"
            "• Xóa tất cả thư mục profile cũ\n"
            "• GIỮ LẠI ChromeDriver (không cần tải lại)\n"
            "• Giải phóng dung lượng ổ cứng\n"
            "• Reset danh sách profiles\n"
            "• KHÔNG ảnh hưởng đến profiles đang hoạt động\n\n"
            "Tiếp tục?"
        )
        
        if not result:
            return
        
        def cleanup_thread():
            try:
                self.update_status("🧹 Đang dọn dẹp thư mục...", 'yellow')
                
                # Đóng tất cả profiles trước
                closed_count = self.manager.close_all_profiles()
                if closed_count > 0:
                    self.update_info(f"✅ Đã đóng {closed_count} profiles")
                
                # Đếm số thư mục trước khi xóa
                import os
                import shutil
                chrome_profiles_dir = "chrome_profiles"
                
                if not os.path.exists(chrome_profiles_dir):
                    self.update_status("✅ Không có thư mục nào để dọn dẹp!", 'lightgreen')
                    self.update_info("📁 Thư mục chrome_profiles không tồn tại")
                    return
                
                # Đếm các thư mục con
                subdirs = []
                total_size = 0
                
                for item in os.listdir(chrome_profiles_dir):
                    item_path = os.path.join(chrome_profiles_dir, item)
                    if os.path.isdir(item_path):
                        subdirs.append(item)
                        # Tính kích thước thư mục
                        for root, dirs, files in os.walk(item_path):
                            for file in files:
                                try:
                                    total_size += os.path.getsize(os.path.join(root, file))
                                except:
                                    pass
                
                if not subdirs:
                    self.update_status("✅ Không có thư mục nào để dọn dẹp!", 'lightgreen')
                    self.update_info("📁 Thư mục chrome_profiles đã sạch")
                    return
                
                # Xóa từng thư mục profile nhưng GIỮ LẠI ChromeDriver
                chromedriver_dirs = [d for d in subdirs if d.startswith('chromedriver')]
                profile_dirs = [d for d in subdirs if not d.startswith('chromedriver')]
                
                self.update_info(f"🗂️ Đang xóa {len(profile_dirs)} thư mục profile...")
                self.update_info(f"💾 Giữ lại {len(chromedriver_dirs)} thư mục ChromeDriver")
                
                # Xóa chỉ các thư mục profile, giữ lại ChromeDriver
                for profile_dir in profile_dirs:
                    profile_path = os.path.join(chrome_profiles_dir, profile_dir)
                    try:
                        shutil.rmtree(profile_path)
                        print(f"🗑️ Đã xóa: {profile_dir}")
                    except Exception as e:
                        print(f"⚠️ Không thể xóa {profile_dir}: {e}")
                
                # Xóa file profiles_config.json để reset cấu hình
                config_file = os.path.join(chrome_profiles_dir, "profiles_config.json")
                if os.path.exists(config_file):
                    os.remove(config_file)
                    print("🗑️ Đã reset file cấu hình profiles")
                
                # Tính lại kích thước đã xóa (chỉ profile dirs)
                profile_size = 0
                for profile_dir in profile_dirs:
                    profile_path = os.path.join(chrome_profiles_dir, profile_dir)
                    if os.path.exists(profile_path):
                        for root, dirs, files in os.walk(profile_path):
                            for file in files:
                                try:
                                    profile_size += os.path.getsize(os.path.join(root, file))
                                except:
                                    pass
                
                size_mb = profile_size / (1024 * 1024) if profile_size > 0 else total_size / (1024 * 1024)
                self.update_status("✅ Dọn dẹp hoàn tất!", 'lightgreen')
                self.update_info(
                    f"🧹 Đã dọn dẹp thành công!\n"
                    f"📁 Đã xóa: {len(profile_dirs)} thư mục profile\n"
                    f"💾 Giữ lại: {len(chromedriver_dirs)} ChromeDriver\n"
                    f"💾 Giải phóng: {size_mb:.1f} MB\n"
                    f"⚡ Lần sau sẽ khởi động nhanh hơn!"
                )
                
                # Refresh danh sách profiles
                self.refresh_profiles()
                
            except Exception as e:
                self.update_status("❌ Lỗi dọn dẹp!", 'red')
                messagebox.showerror("Lỗi", f"Lỗi khi dọn dẹp thư mục: {str(e)}")
                self.update_info(f"❌ Lỗi: {str(e)}")
        
        threading.Thread(target=cleanup_thread, daemon=True).start()

    def close_profile(self):
        """Đóng profile"""
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Cảnh báo", "Vui lòng chọn profile để đóng!")
            return
        
        item = self.tree.item(selected[0])
        profile_name = item['values'][0]
        
        if profile_name not in self.active_profiles:
            messagebox.showinfo("Thông báo", f"Profile '{profile_name}' chưa được mở!")
            return
        
        # Đóng profile trong thread riêng
        def close_thread():
            try:
                self.update_status("⏹️ Đang đóng profile...", 'yellow')
                
                success = self.manager.close_profile(profile_name)
                
                if success:
                    self.update_status("✅ Profile đã đóng!", 'lightgreen')
                    self.update_info(f"⏹️ Profile '{profile_name}' đã được đóng thành công!")
                    self.refresh_profiles()
                else:
                    self.update_status("❌ Đóng profile thất bại!", 'red')
                    messagebox.showerror("Lỗi", "Không thể đóng profile!")
                    
            except Exception as e:
                self.update_status("❌ Lỗi đóng profile!", 'red')
                messagebox.showerror("Lỗi", f"Lỗi khi đóng profile: {str(e)}")
        
        threading.Thread(target=close_thread, daemon=True).start()
    
    def delete_profile(self):
        """Xóa profile"""
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Cảnh báo", "Vui lòng chọn profile để xóa!")
            return
        
        item = self.tree.item(selected[0])
        profile_name = item['values'][0]
        
        # Xác nhận xóa
        if not messagebox.askyesno("Xác nhận", f"Bạn có chắc muốn xóa profile '{profile_name}'?\nThao tác này không thể hoàn tác!"):
            return
        
        # Xóa profile trong thread riêng
        def delete_thread():
            try:
                self.update_status("🗑️ Đang xóa profile...", 'yellow')
                
                success = self.manager.delete_profile(profile_name)
                
                if success:
                    self.update_status("✅ Profile đã xóa!", 'lightgreen')
                    self.update_info(f"🗑️ Profile '{profile_name}' đã được xóa thành công!")
                    self.refresh_profiles()
                else:
                    self.update_status("❌ Xóa profile thất bại!", 'red')
                    messagebox.showerror("Lỗi", "Không thể xóa profile!")
                    
            except Exception as e:
                self.update_status("❌ Lỗi xóa profile!", 'red')
                messagebox.showerror("Lỗi", f"Lỗi khi xóa profile: {str(e)}")
        
        threading.Thread(target=delete_thread, daemon=True).start()
    
    def refresh_profiles(self):
        """Refresh danh sách profiles"""
        try:
            # Clear treeview
            for item in self.tree.get_children():
                self.tree.delete(item)
            
            # Get profiles
            self.profiles = self.manager.get_all_profiles()
            self.active_profiles = self.manager.get_active_profiles()
            
            # Add to treeview
            for name, info in self.profiles.items():
                status = "🟢 Active" if name in self.active_profiles else "⚪ Inactive"
                directory = info.get('user_data_dir', 'N/A')
                actions = "▶️ Running" if name in self.active_profiles else "⏸️ Stopped"
                
                self.tree.insert('', 'end', values=(name, status, directory, actions))
            
            # Update info
            total = len(self.profiles)
            active = len(self.active_profiles)
            self.update_info(f"📊 Tổng cộng: {total} profiles | 🟢 Đang chạy: {active} | ⚪ Dừng: {total - active}")
            
        except Exception as e:
            self.update_status("❌ Lỗi refresh!", 'red')
            print(f"Refresh error: {e}")
    
    def on_profile_double_click(self, event):
        """Xử lý double click trên profile - mở GUI mode"""
        selected = self.tree.selection()
        if selected:
            item = self.tree.item(selected[0])
            profile_name = item['values'][0]
            
            if profile_name in self.active_profiles:
                self.close_profile()
            else:
                # Mở GUI mode khi double-click
                self.open_profile()
    
    def auto_refresh(self):
        """Auto refresh profiles"""
        if self.auto_refresh_var.get():
            self.refresh_profiles()
        
        # Schedule next refresh
        self.root.after(3000, self.auto_refresh)
    
    def run(self):
        """Chạy GUI"""
        try:
            print("🖥️ Đang khởi động GUI...")
            print("📱 Cửa sổ GUI sẽ hiển thị trong giây lát...")
            
            self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
            
            # Đảm bảo cửa sổ visible
            self.root.deiconify()
            self.root.lift()
            self.root.focus_force()
            
            print("✅ GUI đã sẵn sàng!")
            self.root.mainloop()
            
        except Exception as e:
            print(f"❌ Lỗi GUI: {str(e)}")
            messagebox.showerror("Lỗi", f"Lỗi GUI: {str(e)}")
    
    def on_closing(self):
        """Xử lý khi đóng ứng dụng"""
        try:
            # Đóng tất cả profiles
            self.manager.close_all_profiles()
            self.root.destroy()
        except:
            self.root.destroy()

def main():
    """Main function"""
    try:
        app = ProfileManagerGUI()
        app.run()
    except Exception as e:
        messagebox.showerror("Lỗi", f"Không thể khởi động ứng dụng: {str(e)}")

if __name__ == "__main__":
    main()
