#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Simple GUI Launcher cho Google Profile Manager
"""

import sys
import os

def main():
    """Launch GUI directly"""
    print("🚀 GOOGLE PROFILE MANAGER - GUI")
    print("=" * 50)
    print("🖥️ Đang khởi động giao diện GUI...")
    print("📱 Cửa sổ sẽ hiển thị trong giây lát...")
    print()
    
    try:
        # Import và chạy GUI
        from gui_profile_manager import ProfileManagerGUI
        
        print("✨ Khởi tạo GUI...")
        app = ProfileManagerGUI()
        
        print("🎯 Hiển thị GUI...")
        app.run()
        
        print("\n👋 GUI đã đóng. Tạm biệt!")
        
    except KeyboardInterrupt:
        print("\n👋 Đã hủy bởi người dùng.")
        
    except ImportError as e:
        print(f"❌ Lỗi import: {str(e)}")
        print("💡 Hãy đảm bảo đã cài đặt đầy đủ requirements:")
        print("   pip install -r requirements.txt")
        
    except Exception as e:
        print(f"❌ Lỗi không mong muốn: {str(e)}")
        print("💡 Thử chạy lại hoặc kiểm tra console để biết thêm chi tiết.")

if __name__ == "__main__":
    main()
