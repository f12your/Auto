#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Google Profile Manager - Tool quản lý nhiều profile Google Chrome
Sử dụng ChromeDriver 114.0.5735.90 ổn định
"""

import time
from google_profile_manager import GoogleProfileManager


def main():
    """Hàm main demo các chức năng của GoogleProfileManager"""
    
    print("🚀 Google Profile Manager - ChromeDriver 114")
    print("=" * 50)
    
    # Khởi tạo manager
    manager = GoogleProfileManager()
    
    while True:
        print("\n" + "="*50)
        print("🔧 GOOGLE PROFILE MANAGER")
        print("="*50)
        print("1. Tạo profile mới")
        print("2. Mở profile")
        print("3. Đóng profile")
        print("4. Đóng tất cả profiles")
        print("5. Chuyển đổi profile")
        print("6. Xem danh sách profiles")
        print("7. Xem thông tin profile")
        print("8. Điều hướng đến Google")
        print("9. Xóa profile")
        print("0. Thoát")
        print("="*50)
        
        choice = input("Chọn chức năng (0-9): ").strip()
        
        if choice == "0":
            print("👋 Tạm biệt!")
            manager.close_all_profiles()
            break
            
        elif choice == "1":
            profile_name = input("Nhập tên profile: ").strip()
            if profile_name:
                manager.create_profile(profile_name)
            else:
                print("❌ Tên profile không được để trống!")
                
        elif choice == "2":
            profiles = manager.get_profile_names()
            if not profiles:
                print("❌ Chưa có profile nào!")
                continue
                
            print("Danh sách profiles:")
            for i, profile in enumerate(profiles, 1):
                status = "🟢 Active" if profile in manager.get_active_profiles() else "🔴 Inactive"
                print(f"{i}. {profile} - {status}")
            
            try:
                profile_idx = int(input("Chọn profile (số thứ tự): ")) - 1
                if 0 <= profile_idx < len(profiles):
                    profile_name = profiles[profile_idx]
                    headless = input("Chạy headless? (y/n): ").lower() == 'y'
                    manager.open_profile(profile_name, headless)
                else:
                    print("❌ Lựa chọn không hợp lệ!")
            except ValueError:
                print("❌ Vui lòng nhập số!")
                
        elif choice == "3":
            active_profiles = manager.get_active_profiles()
            if not active_profiles:
                print("❌ Không có profile nào đang mở!")
                continue
                
            print("Profiles đang mở:")
            for i, profile in enumerate(active_profiles, 1):
                print(f"{i}. {profile}")
            
            try:
                profile_idx = int(input("Chọn profile để đóng (số thứ tự): ")) - 1
                if 0 <= profile_idx < len(active_profiles):
                    profile_name = active_profiles[profile_idx]
                    manager.close_profile(profile_name)
                else:
                    print("❌ Lựa chọn không hợp lệ!")
            except ValueError:
                print("❌ Vui lòng nhập số!")
                
        elif choice == "4":
            manager.close_all_profiles()
            
        elif choice == "5":
            active_profiles = manager.get_active_profiles()
            if not active_profiles:
                print("❌ Không có profile nào đang mở!")
                continue
                
            print("Profiles đang mở:")
            for i, profile in enumerate(active_profiles, 1):
                print(f"{i}. {profile}")
            
            try:
                profile_idx = int(input("Chọn profile để chuyển đổi (số thứ tự): ")) - 1
                if 0 <= profile_idx < len(active_profiles):
                    profile_name = active_profiles[profile_idx]
                    driver = manager.switch_to_profile(profile_name)
                    if driver:
                        print(f"✅ Đã chuyển sang profile '{profile_name}'!")
                        print("Bạn có thể sử dụng driver để thao tác với browser...")
                else:
                    print("❌ Lựa chọn không hợp lệ!")
            except ValueError:
                print("❌ Vui lòng nhập số!")
                
        elif choice == "6":
            all_profiles = manager.get_profile_names()
            active_profiles = manager.get_active_profiles()
            
            if not all_profiles:
                print("❌ Chưa có profile nào!")
                continue
                
            print("\n📋 DANH SÁCH PROFILES:")
            print("-" * 40)
            for profile in all_profiles:
                status = "🟢 Active" if profile in active_profiles else "🔴 Inactive"
                print(f"• {profile} - {status}")
            print("-" * 40)
            print(f"Tổng: {len(all_profiles)} profiles | Đang mở: {len(active_profiles)}")
            
        elif choice == "7":
            profiles = manager.get_profile_names()
            if not profiles:
                print("❌ Chưa có profile nào!")
                continue
                
            print("Danh sách profiles:")
            for i, profile in enumerate(profiles, 1):
                print(f"{i}. {profile}")
            
            try:
                profile_idx = int(input("Chọn profile để xem thông tin (số thứ tự): ")) - 1
                if 0 <= profile_idx < len(profiles):
                    profile_name = profiles[profile_idx]
                    info = manager.get_profile_info(profile_name)
                    if info:
                        print(f"\n📊 THÔNG TIN PROFILE: {profile_name}")
                        print("-" * 40)
                        for key, value in info.items():
                            print(f"• {key}: {value}")
                        print("-" * 40)
                else:
                    print("❌ Lựa chọn không hợp lệ!")
            except ValueError:
                print("❌ Vui lòng nhập số!")
                
        elif choice == "8":
            active_profiles = manager.get_active_profiles()
            if not active_profiles:
                print("❌ Không có profile nào đang mở!")
                continue
                
            print("Profiles đang mở:")
            for i, profile in enumerate(active_profiles, 1):
                print(f"{i}. {profile}")
            
            try:
                profile_idx = int(input("Chọn profile để điều hướng (số thứ tự): ")) - 1
                if 0 <= profile_idx < len(active_profiles):
                    profile_name = active_profiles[profile_idx]
                    manager.navigate_to_google(profile_name)
                else:
                    print("❌ Lựa chọn không hợp lệ!")
            except ValueError:
                print("❌ Vui lòng nhập số!")
                
        elif choice == "9":
            profiles = manager.get_profile_names()
            if not profiles:
                print("❌ Chưa có profile nào!")
                continue
                
            print("Danh sách profiles:")
            for i, profile in enumerate(profiles, 1):
                status = "🟢 Active" if profile in manager.get_active_profiles() else "🔴 Inactive"
                print(f"{i}. {profile} - {status}")
            
            try:
                profile_idx = int(input("Chọn profile để xóa (số thứ tự): ")) - 1
                if 0 <= profile_idx < len(profiles):
                    profile_name = profiles[profile_idx]
                    confirm = input(f"Bạn có chắc muốn xóa profile '{profile_name}'? (y/n): ").lower()
                    if confirm == 'y':
                        manager.delete_profile(profile_name)
                    else:
                        print("❌ Đã hủy xóa profile!")
                else:
                    print("❌ Lựa chọn không hợp lệ!")
            except ValueError:
                print("❌ Vui lòng nhập số!")
                
        else:
            print("❌ Lựa chọn không hợp lệ!")
        
        input("\nNhấn Enter để tiếp tục...")


def demo_quick_start():
    """Demo nhanh các chức năng cơ bản"""
    print("🚀 DEMO NHANH GOOGLE PROFILE MANAGER")
    print("="*50)
    
    # Khởi tạo manager
    manager = GoogleProfileManager()
    
    # Tạo profile demo
    print("1. Tạo profile demo...")
    manager.create_profile("demo_profile_1")
    manager.create_profile("demo_profile_2")
    
    # Mở profiles
    print("\n2. Mở profiles...")
    manager.open_profile("demo_profile_1", headless=False)
    manager.open_profile("demo_profile_2", headless=False)
    
    # Xem danh sách
    print("\n3. Danh sách profiles:")
    all_profiles = manager.get_profile_names()
    active_profiles = manager.get_active_profiles()
    
    for profile in all_profiles:
        status = "🟢 Active" if profile in active_profiles else "🔴 Inactive"
        print(f"• {profile} - {status}")
    
    # Chờ 5 giây
    print("\n4. Chờ 5 giây để xem kết quả...")
    time.sleep(5)
    
    # Đóng tất cả
    print("\n5. Đóng tất cả profiles...")
    manager.close_all_profiles()
    
    print("\n✅ Demo hoàn thành!")


if __name__ == "__main__":
    print("Chọn chế độ:")
    print("1. Menu tương tác")
    print("2. Demo nhanh")
    
    mode = input("Chọn (1/2): ").strip()
    
    if mode == "1":
        main()
    elif mode == "2":
        demo_quick_start()
    else:
        print("❌ Lựa chọn không hợp lệ!")
