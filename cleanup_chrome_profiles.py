#!/usr/bin/env python3
"""
🧹 Chrome Profiles Cleanup Tool
Công cụ dọn dẹp thư mục chrome_profiles

Sử dụng:
    python cleanup_chrome_profiles.py
"""

import os
import shutil
import sys
from pathlib import Path

def get_directory_size(path):
    """Tính kích thước thư mục"""
    total_size = 0
    try:
        for root, dirs, files in os.walk(path):
            for file in files:
                file_path = os.path.join(root, file)
                try:
                    total_size += os.path.getsize(file_path)
                except (OSError, FileNotFoundError):
                    pass
    except (OSError, FileNotFoundError):
        pass
    return total_size

def format_size(size_bytes):
    """Format kích thước file"""
    if size_bytes == 0:
        return "0 B"
    
    size_names = ["B", "KB", "MB", "GB", "TB"]
    i = 0
    size = float(size_bytes)
    
    while size >= 1024.0 and i < len(size_names) - 1:
        size /= 1024.0
        i += 1
    
    return f"{size:.1f} {size_names[i]}"

def main():
    print("🧹 CHROME PROFILES CLEANUP TOOL")
    print("=" * 50)
    
    chrome_profiles_dir = "chrome_profiles"
    
    # Kiểm tra thư mục tồn tại
    if not os.path.exists(chrome_profiles_dir):
        print("✅ Không có thư mục chrome_profiles để dọn dẹp!")
        print("📁 Thư mục đã sạch sẽ.")
        return
    
    # Đếm các thư mục con
    subdirs = []
    files = []
    total_size = 0
    
    print(f"🔍 Đang quét thư mục {chrome_profiles_dir}...")
    
    try:
        for item in os.listdir(chrome_profiles_dir):
            item_path = os.path.join(chrome_profiles_dir, item)
            if os.path.isdir(item_path):
                subdirs.append(item)
                dir_size = get_directory_size(item_path)
                total_size += dir_size
                print(f"📁 {item} ({format_size(dir_size)})")
            elif os.path.isfile(item_path):
                files.append(item)
                file_size = os.path.getsize(item_path)
                total_size += file_size
                print(f"📄 {item} ({format_size(file_size)})")
    except Exception as e:
        print(f"❌ Lỗi khi quét thư mục: {e}")
        return
    
    # Hiển thị thống kê
    print("\n📊 THỐNG KÊ:")
    print(f"📁 Thư mục con: {len(subdirs)}")
    print(f"📄 Files: {len(files)}")
    print(f"💾 Tổng kích thước: {format_size(total_size)}")
    
    if len(subdirs) == 0 and len(files) == 0:
        print("✅ Thư mục chrome_profiles đã sạch!")
        return
    
    # Xác nhận xóa
    print(f"\n⚠️  SẮP XÓA:")
    if subdirs:
        print(f"📁 {len(subdirs)} thư mục con")
    if files:
        print(f"📄 {len(files)} files")
    print(f"💾 Giải phóng: {format_size(total_size)}")
    
    print(f"\n🗑️  Điều này sẽ XÓA CÁC PROFILES cũ trong {chrome_profiles_dir}/")
    print("✅ GIỮ LẠI: ChromeDriver (không cần tải lại)")
    print("⚠️  Xóa: profiles cũ, cache, cookies, user data")
    print("✅ KHÔNG ảnh hưởng đến profiles đang hoạt động")
    
    # Xác nhận
    response = input("\n❓ Bạn có chắc chắn muốn tiếp tục? (yes/no): ").lower().strip()
    
    if response not in ['yes', 'y']:
        print("🚫 Đã hủy. Không có gì bị xóa.")
        return
    
    # Thực hiện xóa THÔNG MINH - giữ lại ChromeDriver
    try:
        print(f"\n🧹 Đang dọn dẹp profiles...")
        
        # Phân loại thư mục
        chromedriver_dirs = [d for d in subdirs if d.startswith('chromedriver')]
        profile_dirs = [d for d in subdirs if not d.startswith('chromedriver')]
        
        print(f"💾 Giữ lại: {len(chromedriver_dirs)} ChromeDriver")
        print(f"🗑️ Xóa: {len(profile_dirs)} profile directories")
        
        # Xóa chỉ profile directories
        deleted_size = 0
        for profile_dir in profile_dirs:
            profile_path = os.path.join(chrome_profiles_dir, profile_dir)
            try:
                dir_size = get_directory_size(profile_path)
                shutil.rmtree(profile_path)
                deleted_size += dir_size
                print(f"  ✅ Đã xóa: {profile_dir}")
            except Exception as e:
                print(f"  ❌ Lỗi xóa {profile_dir}: {e}")
        
        # Xóa các files không cần thiết (trừ ChromeDriver)
        for file in files:
            if file != 'profiles_config.json':
                continue
            file_path = os.path.join(chrome_profiles_dir, file)
            try:
                file_size = os.path.getsize(file_path)
                os.remove(file_path)
                deleted_size += file_size
                print(f"  ✅ Đã xóa: {file}")
            except Exception as e:
                print(f"  ❌ Lỗi xóa {file}: {e}")
        
        print("\n✅ DỌN DẸP HOÀN TẤT!")
        print(f"📁 Đã xóa: {len(profile_dirs)} profile directories")
        print(f"💾 Giữ lại: {len(chromedriver_dirs)} ChromeDriver")
        print(f"💾 Đã giải phóng: {format_size(deleted_size)}")
        print(f"⚡ Lần sau sẽ khởi động nhanh hơn!")
        
    except Exception as e:
        print(f"\n❌ LỖI KHI XÓA: {e}")
        print("💡 Có thể cần chạy với quyền admin hoặc đóng Chrome trước")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n🚫 Đã hủy bởi người dùng.")
    except Exception as e:
        print(f"\n❌ Lỗi không mong đợi: {e}")
    
    input("\n⏎ Nhấn Enter để thoát...")
