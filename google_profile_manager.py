#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Google Profile Manager - Tool quản lý nhiều profile Google Chrome
Sử dụng ChromeDriver 114.0.5735.90 ổn định
"""

import os
import time
import json
import platform
import shutil
import requests
import zipfile
from typing import Dict, List, Optional
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options


class GoogleProfileManager:
    """
    Tool quản lý nhiều profile Google Chrome sử dụng Selenium
    Sử dụng ChromeDriver 114.0.5735.90 ổn định
    """
    
    def __init__(self, profiles_dir: str = "chrome_profiles"):
        """
        Khởi tạo GoogleProfileManager
        
        Args:
            profiles_dir (str): Thư mục chứa các profile Chrome
        """
        self.profiles_dir = profiles_dir
        self.active_drivers: Dict[str, webdriver.Chrome] = {}
        self.profile_configs: Dict[str, dict] = {}
        self.chrome_driver_path = None
        
        # Tạo thư mục profiles nếu chưa tồn tại
        if not os.path.exists(profiles_dir):
            os.makedirs(profiles_dir)
            
        # Load cấu hình profiles
        self._load_profile_configs()
        
        # Thiết lập ChromeDriver 114
        self._setup_chrome_driver_114()
    
    def _load_profile_configs(self):
        """Load cấu hình profiles từ file JSON"""
        config_file = os.path.join(self.profiles_dir, "profiles_config.json")
        if os.path.exists(config_file):
            with open(config_file, 'r', encoding='utf-8') as f:
                self.profile_configs = json.load(f)
        else:
            self._save_profile_configs()
    
    def _save_profile_configs(self):
        """Lưu cấu hình profiles vào file JSON"""
        config_file = os.path.join(self.profiles_dir, "profiles_config.json")
        with open(config_file, 'w', encoding='utf-8') as f:
            json.dump(self.profile_configs, f, indent=2, ensure_ascii=False)
    
    def _get_chrome_version(self):
        """Lấy phiên bản Chrome đã cài đặt"""
        try:
            if platform.system().lower() == "windows":
                # Windows - thử nhiều cách
                try:
                    import winreg
                    key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Google\Chrome\BLBeacon")
                    version, _ = winreg.QueryValueEx(key, "version")
                    winreg.CloseKey(key)
                    return version.split('.')[0]
                except:
                    try:
                        # Thử đường dẫn khác
                        import winreg
                        key = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Google\Chrome\BLBeacon")
                        version, _ = winreg.QueryValueEx(key, "version")
                        winreg.CloseKey(key)
                        return version.split('.')[0]
                    except:
                        pass
                
                # Thử tìm trong Program Files
                import subprocess
                chrome_paths = [
                    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
                    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
                    os.path.expanduser(r"~\AppData\Local\Google\Chrome\Application\chrome.exe")
                ]
                
                for chrome_path in chrome_paths:
                    if os.path.exists(chrome_path):
                        try:
                            result = subprocess.run([chrome_path, "--version"], 
                                                  capture_output=True, text=True, timeout=10)
                            if result.returncode == 0:
                                version = result.stdout.strip().split()[-1]
                                return version.split('.')[0]
                        except:
                            continue
                
                return None
            else:
                # Linux/macOS
                import subprocess
                result = subprocess.run(['google-chrome', '--version'], capture_output=True, text=True)
                if result.returncode == 0:
                    version = result.stdout.strip().split()[-1]
                    return version.split('.')[0]
                return None
        except:
            return None

    def _setup_chrome_driver_114(self):
        """Thiết lập ChromeDriver tương thích với Chrome hiện tại"""
        try:
            # Lấy phiên bản Chrome hiện tại
            chrome_version = self._get_chrome_version()
            if chrome_version:
                print(f"🔍 Đã tìm thấy Chrome version: {chrome_version}")
            else:
                print("⚠️ Không thể xác định phiên bản Chrome, sử dụng ChromeDriver 114")
                chrome_version = "114"
            
            print(f"🔧 Đang thiết lập ChromeDriver cho Chrome {chrome_version}...")
            
            # Kiểm tra ChromeDriver đã có chưa
            driver_dir = os.path.join(self.profiles_dir, f"chromedriver_{chrome_version}")
            driver_path = os.path.join(driver_dir, "chromedriver.exe" if platform.system().lower() == "windows" else "chromedriver")
            
            if os.path.exists(driver_path):
                self.chrome_driver_path = driver_path
                print(f"✅ ChromeDriver {chrome_version} đã có sẵn: {driver_path}")
                return
            
            # Thử tải ChromeDriver tương ứng với phiên bản Chrome
            success = False
            versions_to_try = [chrome_version]
            
            # Nếu không tìm thấy phiên bản chính xác, thử các phiên bản gần nhất
            if chrome_version and chrome_version.isdigit():
                for i in range(1, 5):
                    versions_to_try.append(str(int(chrome_version) - i))
            
            for try_version in versions_to_try:
                try:
                    print(f"📥 Đang thử tải ChromeDriver {try_version}...")
                    
                    # Thử tải từ Chrome for Testing API trước
                    if self._download_chrome_for_testing(try_version, driver_dir):
                        success = True
                        break
                    
                    # Nếu không có, thử Google Storage
                    if self._download_from_google_storage(try_version, driver_dir):
                        success = True
                        break
                        
                except Exception as e:
                    print(f"⚠️ Lỗi khi tải ChromeDriver {try_version}: {str(e)}")
                    continue
            
            if not success:
                raise Exception("Không thể tải ChromeDriver cho bất kỳ phiên bản nào")
            
        except Exception as e:
            print(f"❌ Lỗi khi thiết lập ChromeDriver: {str(e)}")
            self.chrome_driver_path = None

    def _download_chrome_for_testing(self, version, driver_dir):
        """Tải ChromeDriver từ Chrome for Testing"""
        try:
            print(f"🔄 Đang tải từ Chrome for Testing...")
            
            # Tìm phiên bản gần nhất
            versions_url = "https://googlechromelabs.github.io/chrome-for-testing/known-good-versions-with-downloads.json"
            response = requests.get(versions_url, timeout=30)
            
            if response.status_code != 200:
                return False
            
            data = response.json()
            versions = data.get("versions", [])
            
            # Tìm phiên bản phù hợp
            target_version = None
            for v in reversed(versions):  # Từ mới nhất đến cũ nhất
                if v["version"].startswith(version + "."):
                    target_version = v
                    break
            
            if not target_version:
                return False
            
            print(f"📥 Đang tải ChromeDriver version: {target_version['version']}")
            
            # Tìm download URL
            downloads = target_version.get("downloads", {})
            chromedriver_downloads = downloads.get("chromedriver", [])
            
            if not chromedriver_downloads:
                return False
            
            # Tìm platform phù hợp
            platform_name = "win32" if platform.system().lower() == "windows" else "linux64"
            download_info = None
            
            for download in chromedriver_downloads:
                if download["platform"] == platform_name:
                    download_info = download
                    break
            
            if not download_info:
                return False
            
            # Tải file
            download_url = download_info["url"]
            print(f"📥 Đang tải từ: {download_url}")
            
            response = requests.get(download_url, timeout=60)
            if response.status_code != 200:
                return False
            
            # Tạo thư mục
            if os.path.exists(driver_dir):
                shutil.rmtree(driver_dir)
            os.makedirs(driver_dir)
            
            # Lưu và giải nén
            zip_path = os.path.join(driver_dir, "chromedriver.zip")
            with open(zip_path, 'wb') as f:
                f.write(response.content)
            
            with zipfile.ZipFile(zip_path, 'r') as zip_ref:
                zip_ref.extractall(driver_dir)
            
            # Xóa file zip
            os.remove(zip_path)
            
            # Tìm file chromedriver trong thư mục đã giải nén
            driver_name = "chromedriver.exe" if platform.system().lower() == "windows" else "chromedriver"
            
            # Tìm file trong các thư mục con
            for root, dirs, files in os.walk(driver_dir):
                if driver_name in files:
                    self.chrome_driver_path = os.path.join(root, driver_name)
                    break
            else:
                return False
            
            # Cấp quyền thực thi
            os.chmod(self.chrome_driver_path, 0o755)
            
            print(f"✅ Đã tải ChromeDriver từ Chrome for Testing: {self.chrome_driver_path}")
            return True
            
        except Exception as e:
            print(f"⚠️ Lỗi Chrome for Testing: {str(e)}")
            return False

    def _download_from_google_storage(self, version, driver_dir):
        """Tải ChromeDriver từ Google Storage"""
        try:
            print(f"🔄 Đang tải từ Google Storage...")
            
            # Tải ChromeDriver tương ứng
            driver_url = f"https://chromedriver.storage.googleapis.com/LATEST_RELEASE_{version}"
            response = requests.get(driver_url, timeout=30)
            
            if response.status_code != 200:
                return False
            
            driver_version = response.text.strip()
            print(f"📥 Đang tải ChromeDriver version: {driver_version}")
            
            # URL tải ChromeDriver
            if platform.system().lower() == "windows":
                download_url = f"https://chromedriver.storage.googleapis.com/{driver_version}/chromedriver_win32.zip"
                driver_name = "chromedriver.exe"
            else:
                download_url = f"https://chromedriver.storage.googleapis.com/{driver_version}/chromedriver_linux64.zip"
                driver_name = "chromedriver"
            
            # Tải file
            response = requests.get(download_url, timeout=60)
            if response.status_code != 200:
                return False
            
            # Tạo thư mục
            if os.path.exists(driver_dir):
                shutil.rmtree(driver_dir)
            os.makedirs(driver_dir)
            
            # Lưu và giải nén
            zip_path = os.path.join(driver_dir, "chromedriver.zip")
            with open(zip_path, 'wb') as f:
                f.write(response.content)
            
            with zipfile.ZipFile(zip_path, 'r') as zip_ref:
                zip_ref.extractall(driver_dir)
            
            # Xóa file zip
            os.remove(zip_path)
            
            # Đặt đường dẫn
            self.chrome_driver_path = os.path.join(driver_dir, driver_name)
            
            if not os.path.exists(self.chrome_driver_path):
                return False
            
            # Cấp quyền thực thi
            os.chmod(self.chrome_driver_path, 0o755)
            
            print(f"✅ Đã tải ChromeDriver từ Google Storage: {self.chrome_driver_path}")
            return True
            
        except Exception as e:
            print(f"⚠️ Lỗi Google Storage: {str(e)}")
            return False
    
    def create_profile(self, profile_name: str, user_data_dir: str = None) -> bool:
        """
        Tạo profile mới
        
        Args:
            profile_name (str): Tên profile
            user_data_dir (str): Đường dẫn thư mục user data (tùy chọn)
            
        Returns:
            bool: True nếu tạo thành công
        """
        try:
            if user_data_dir is None:
                user_data_dir = os.path.join(self.profiles_dir, profile_name)
            
            # Tạo thư mục profile
            if not os.path.exists(user_data_dir):
                os.makedirs(user_data_dir)
            
            # Lưu cấu hình profile
            self.profile_configs[profile_name] = {
                "user_data_dir": user_data_dir,
                "created_at": time.strftime("%Y-%m-%d %H:%M:%S"),
                "status": "inactive"
            }
            self._save_profile_configs()
            
            print(f"✅ Đã tạo profile '{profile_name}' thành công!")
            return True
            
        except Exception as e:
            print(f"❌ Lỗi khi tạo profile '{profile_name}': {str(e)}")
            return False
    
    def open_profile(self, profile_name: str, headless: bool = False) -> bool:
        """
        Mở profile Chrome
        
        Args:
            profile_name (str): Tên profile
            headless (bool): Chạy ở chế độ headless
            
        Returns:
            bool: True nếu mở thành công
        """
        try:
            if profile_name not in self.profile_configs:
                print(f"❌ Profile '{profile_name}' chưa tồn tại!")
                return False
            
            if profile_name in self.active_drivers:
                print(f"⚠️ Profile '{profile_name}' đã được mở!")
                return True
            
            # Kiểm tra ChromeDriver
            if not self.chrome_driver_path or not os.path.exists(self.chrome_driver_path):
                print("❌ ChromeDriver chưa được thiết lập!")
                return False
            
            # Tạo Chrome options với các cấu hình khác nhau cho retry
            def create_chrome_options(attempt=0):
                chrome_options = Options()
                
                # Tạo user data directory với đường dẫn đơn giản và an toàn
                base_user_data_dir = self.profile_configs[profile_name]['user_data_dir']
                
                # Tạo đường dẫn đơn giản, tránh ký tự đặc biệt
                safe_profile_name = "".join(c for c in profile_name if c.isalnum() or c in ('_', '-'))
                timestamp = int(time.time())
                
                # Sử dụng đường dẫn tuyệt đối để tránh lỗi
                safe_user_data_dir = os.path.abspath(f"chrome_profiles/profile_{safe_profile_name}_{timestamp}_{attempt}")
                
                # Tạo thư mục nếu chưa có
                os.makedirs(safe_user_data_dir, exist_ok=True)
                
                # Cấp quyền đầy đủ cho thư mục
                try:
                    os.chmod(safe_user_data_dir, 0o777)
                except:
                    pass
                
                chrome_options.add_argument(f"--user-data-dir={safe_user_data_dir}")
                
                if attempt == 0:
                    # Lần thử đầu tiên - options ổn định nhất
                    print("🔧 Sử dụng Chrome options đầy đủ...")
                    chrome_options.add_argument("--no-sandbox")
                    chrome_options.add_argument("--disable-dev-shm-usage")
                    chrome_options.add_argument("--disable-web-security")
                    chrome_options.add_argument("--allow-running-insecure-content")
                    chrome_options.add_argument("--disable-features=VizDisplayCompositor")
                    
                    # Thêm options để đảm bảo window hiển thị
                    if not headless:
                        chrome_options.add_argument("--start-maximized")
                        chrome_options.add_argument("--disable-infobars")
                        chrome_options.add_argument("--disable-notifications")
                        chrome_options.add_argument("--force-device-scale-factor=1")
                    chrome_options.add_argument("--disable-gpu")
                    chrome_options.add_argument("--disable-software-rasterizer")
                    chrome_options.add_argument("--disable-background-timer-throttling")
                    chrome_options.add_argument("--disable-backgrounding-occluded-windows")
                    chrome_options.add_argument("--disable-renderer-backgrounding")
                    chrome_options.add_argument("--disable-field-trial-config")
                    chrome_options.add_argument("--disable-back-forward-cache")
                    chrome_options.add_argument("--disable-ipc-flooding-protection")
                    chrome_options.add_argument("--disable-extensions")
                    chrome_options.add_argument("--disable-plugins")
                    chrome_options.add_argument("--disable-default-apps")
                    chrome_options.add_argument("--disable-sync")
                    chrome_options.add_argument("--disable-translate")
                    chrome_options.add_argument("--disable-background-networking")
                    chrome_options.add_argument("--disable-client-side-phishing-detection")
                    chrome_options.add_argument("--disable-component-update")
                    chrome_options.add_argument("--disable-domain-reliability")
                    chrome_options.add_argument("--disable-features=VizDisplayCompositor,TranslateUI,BlinkGenPropertyTrees")
                    chrome_options.add_argument("--disable-hang-monitor")
                    chrome_options.add_argument("--disable-prompt-on-repost")
                    chrome_options.add_argument("--disable-web-security")
                    chrome_options.add_argument("--disable-logging")
                    chrome_options.add_argument("--no-first-run")
                    chrome_options.add_argument("--no-default-browser-check")
                    chrome_options.add_argument("--remote-debugging-port=0")
                    chrome_options.add_argument("--disable-crash-reporter")
                    chrome_options.add_argument("--disable-in-process-stack-traces")
                    chrome_options.add_argument("--disable-logging")
                    chrome_options.add_argument("--disable-dev-tools")
                    chrome_options.add_argument("--silent")
                    chrome_options.add_argument("--log-level=3")
                    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
                    chrome_options.add_experimental_option('useAutomationExtension', False)
                    
                elif attempt == 1:
                    # Lần thử thứ 2 - options cơ bản
                    print("🔧 Sử dụng Chrome options cơ bản...")
                    chrome_options.add_argument("--no-sandbox")
                    chrome_options.add_argument("--disable-dev-shm-usage")
                    chrome_options.add_argument("--disable-gpu")
                    chrome_options.add_argument("--disable-extensions")
                    chrome_options.add_argument("--disable-web-security")
                    chrome_options.add_argument("--disable-features=VizDisplayCompositor")
                    chrome_options.add_argument("--remote-debugging-port=0")
                    chrome_options.add_argument("--no-first-run")
                    chrome_options.add_argument("--disable-logging")
                    chrome_options.add_argument("--log-level=3")
                    
                else:
                    # Lần thử cuối - options tối thiểu
                    print("🔧 Sử dụng Chrome options tối thiểu...")
                    chrome_options.add_argument("--no-sandbox")
                    chrome_options.add_argument("--disable-dev-shm-usage")
                    chrome_options.add_argument("--disable-gpu")
                    chrome_options.add_argument("--remote-debugging-port=0")
                    chrome_options.add_argument("--log-level=3")
                
                if headless:
                    chrome_options.add_argument("--headless=new")  # Sử dụng headless mode mới
                
                return chrome_options
            
            # Khởi tạo driver với retry logic
            max_retries = 3
            driver = None
            
            for attempt in range(max_retries):
                try:
                    print(f"🔄 Thử khởi tạo Chrome (lần {attempt + 1}/{max_retries})...")
                    
                    # Tạo service mới cho mỗi lần thử
                    service = Service(self.chrome_driver_path)
                    
                    # Sử dụng options khác nhau cho mỗi lần thử
                    current_options = create_chrome_options(attempt)
                    
                    driver = webdriver.Chrome(service=service, options=current_options)
                    
                    # Đợi Chrome khởi động lâu hơn
                    print("⏳ Chờ Chrome khởi động...")
                    time.sleep(5)
                    
                    # Test bằng cách truy cập Google
                    print("🌐 Đang truy cập Google...")
                    driver.get("https://www.google.com")
                    
                    # Kiểm tra xem trang đã load chưa
                    driver.implicitly_wait(10)
                    
                    # Nếu không phải headless, maximize window và bring to front
                    if not headless:
                        try:
                            # Maximize window
                            driver.maximize_window()
                            
                            # Bring window to front (Windows specific)
                            if platform.system().lower() == "windows":
                                try:
                                    import win32gui
                                    import win32con
                                    
                                    # Tìm Chrome window
                                    def enum_windows_callback(hwnd, windows):
                                        if win32gui.IsWindowVisible(hwnd):
                                            window_text = win32gui.GetWindowText(hwnd)
                                            if "Google Chrome" in window_text or "Chrome" in window_text:
                                                windows.append(hwnd)
                                        return True
                                    
                                    windows = []
                                    win32gui.EnumWindows(enum_windows_callback, windows)
                                    
                                    if windows:
                                        # Bring to front
                                        hwnd = windows[-1]  # Latest window
                                        win32gui.ShowWindow(hwnd, win32con.SW_RESTORE)
                                        win32gui.SetForegroundWindow(hwnd)
                                        print("📺 Đã đưa Chrome window lên trên (Windows)")
                                except ImportError:
                                    print("📺 Đã maximize cửa sổ Chrome (install pywin32 for better window control)")
                                except Exception as e:
                                    print(f"📺 Đã maximize cửa sổ Chrome (window control error: {e})")
                            else:
                                print("📺 Đã maximize cửa sổ Chrome")
                        except Exception as e:
                            print(f"📺 Window control error: {e}")
                    
                    print("✅ Chrome khởi động thành công!")
                    break
                    
                except Exception as e:
                    print(f"⚠️ Lỗi lần {attempt + 1}: {str(e)}")
                    
                    # Đóng driver nếu đã tạo
                    if driver:
                        try:
                            driver.quit()
                        except:
                            pass
                        driver = None
                    
                    if attempt < max_retries - 1:
                        wait_time = (attempt + 1) * 3  # Tăng thời gian chờ
                        print(f"🔄 Chờ {wait_time} giây trước khi thử lại...")
                        time.sleep(wait_time)
                    else:
                        print("❌ Không thể khởi tạo Chrome sau nhiều lần thử!")
                        raise e
            
            if not driver:
                raise Exception("Không thể tạo driver")
            
            # Lưu driver
            self.active_drivers[profile_name] = driver
            self.profile_configs[profile_name]["status"] = "active"
            self._save_profile_configs()
            
            # Hiển thị thông tin về profile đã mở
            mode_text = "Headless" if headless else "GUI"
            print(f"✅ Đã mở profile '{profile_name}' thành công!")
            print(f"🎯 Chế độ: {mode_text}")
            print(f"🌐 URL hiện tại: {driver.current_url}")
            
            if not headless:
                print("📺 Chrome window đã được maximize và hiển thị")
                print("👀 Kiểm tra taskbar hoặc Alt+Tab để tìm cửa sổ Chrome")
            else:
                print("🔇 Chrome đang chạy ở chế độ headless (không hiển thị)")
            
            return True
            
        except Exception as e:
            print(f"❌ Lỗi khi mở profile '{profile_name}': {str(e)}")
            return False
    
    def close_profile(self, profile_name: str) -> bool:
        """
        Đóng profile Chrome
        
        Args:
            profile_name (str): Tên profile
            
        Returns:
            bool: True nếu đóng thành công
        """
        try:
            if profile_name not in self.active_drivers:
                print(f"⚠️ Profile '{profile_name}' chưa được mở!")
                return False
            
            # Đóng driver
            self.active_drivers[profile_name].quit()
            del self.active_drivers[profile_name]
            
            # Cập nhật trạng thái
            self.profile_configs[profile_name]["status"] = "inactive"
            self._save_profile_configs()
            
            print(f"✅ Đã đóng profile '{profile_name}' thành công!")
            return True
            
        except Exception as e:
            print(f"❌ Lỗi khi đóng profile '{profile_name}': {str(e)}")
            return False
    
    def close_all_profiles(self) -> bool:
        """
        Đóng tất cả profiles đang mở
        
        Returns:
            bool: True nếu đóng thành công
        """
        try:
            for profile_name in list(self.active_drivers.keys()):
                self.close_profile(profile_name)
            
            print("✅ Đã đóng tất cả profiles!")
            return True
            
        except Exception as e:
            print(f"❌ Lỗi khi đóng tất cả profiles: {str(e)}")
            return False
    
    def switch_to_profile(self, profile_name: str) -> Optional[webdriver.Chrome]:
        """
        Chuyển đổi sang profile khác
        
        Args:
            profile_name (str): Tên profile
            
        Returns:
            webdriver.Chrome: Driver của profile được chuyển đổi
        """
        if profile_name not in self.active_drivers:
            print(f"❌ Profile '{profile_name}' chưa được mở!")
            return None
        
        print(f"✅ Đã chuyển sang profile '{profile_name}'!")
        return self.active_drivers[profile_name]
    
    def get_active_profiles(self) -> List[str]:
        """
        Lấy danh sách profiles đang hoạt động
        
        Returns:
            List[str]: Danh sách tên profiles đang hoạt động
        """
        return list(self.active_drivers.keys())
    
    def get_all_profiles(self) -> Dict[str, Dict]:
        """
        Lấy danh sách tất cả profiles với thông tin chi tiết
        
        Returns:
            Dict[str, Dict]: Dictionary chứa thông tin tất cả profiles
        """
        return self.profile_configs.copy()
    
    def get_profile_names(self) -> List[str]:
        """
        Lấy danh sách tên profiles
        
        Returns:
            List[str]: Danh sách tên profiles
        """
        return list(self.profile_configs.keys())
    
    def delete_profile(self, profile_name: str) -> bool:
        """
        Xóa profile
        
        Args:
            profile_name (str): Tên profile
            
        Returns:
            bool: True nếu xóa thành công
        """
        try:
            # Đóng profile nếu đang mở
            if profile_name in self.active_drivers:
                self.close_profile(profile_name)
            
            # Xóa thư mục profile
            if profile_name in self.profile_configs:
                user_data_dir = self.profile_configs[profile_name]["user_data_dir"]
                if os.path.exists(user_data_dir):
                    shutil.rmtree(user_data_dir)
                
                # Xóa khỏi config
                del self.profile_configs[profile_name]
                self._save_profile_configs()
            
            print(f"✅ Đã xóa profile '{profile_name}' thành công!")
            return True
            
        except Exception as e:
            print(f"❌ Lỗi khi xóa profile '{profile_name}': {str(e)}")
            return False
    
    def get_profile_info(self, profile_name: str) -> Optional[dict]:
        """
        Lấy thông tin profile
        
        Args:
            profile_name (str): Tên profile
            
        Returns:
            dict: Thông tin profile
        """
        if profile_name not in self.profile_configs:
            return None
        
        info = self.profile_configs[profile_name].copy()
        info["is_active"] = profile_name in self.active_drivers
        return info
    
    def navigate_to_url(self, profile_name: str, url: str = "https://www.google.com") -> bool:
        """
        Navigate profile đến URL cụ thể
        
        Args:
            profile_name (str): Tên profile
            url (str): URL để navigate đến
            
        Returns:
            bool: True nếu navigate thành công
        """
        if profile_name not in self.active_drivers:
            print(f"❌ Profile '{profile_name}' chưa được mở!")
            return False
        
        try:
            driver = self.active_drivers[profile_name]
            print(f"🌐 Đang navigate đến: {url}")
            driver.get(url)
            
            # Nếu không phải headless, bring window to front
            if "--headless" not in driver.capabilities.get('chrome', {}).get('chromedriverVersion', ''):
                try:
                    driver.switch_to.window(driver.current_window_handle)
                    driver.maximize_window()
                    print("📺 Đã đưa cửa sổ Chrome lên trên")
                except:
                    pass
            
            print(f"✅ Đã navigate đến {url} thành công!")
            return True
            
        except Exception as e:
            print(f"❌ Lỗi khi navigate: {str(e)}")
            return False

    def navigate_to_google(self, profile_name: str) -> bool:
        """
        Điều hướng đến Google
        
        Args:
            profile_name (str): Tên profile
            
        Returns:
            bool: True nếu thành công
        """
        try:
            if profile_name not in self.active_drivers:
                print(f"❌ Profile '{profile_name}' chưa được mở!")
                return False
            
            driver = self.active_drivers[profile_name]
            driver.get("https://www.google.com")
            
            print(f"✅ Đã điều hướng profile '{profile_name}' đến Google!")
            return True
            
        except Exception as e:
            print(f"❌ Lỗi khi điều hướng: {str(e)}")
            return False
    
    def __del__(self):
        """Destructor - đóng tất cả profiles khi object bị hủy"""
        self.close_all_profiles()
