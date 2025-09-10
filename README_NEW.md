# 🚀 Google Profile Manager

Tool quản lý nhiều Chrome Profile với Selenium, có **giao diện GUI đẹp** và tự động tải ChromeDriver phù hợp với Chrome mới nhất.

## ✨ Tính năng

### 🎯 Core Features
- **Tạo và quản lý nhiều Chrome Profile** độc lập
- **Mở Chrome với profile riêng** (headless hoặc GUI)
- **Chuyển đổi giữa các profiles** dễ dàng
- **Xóa profiles** khi không cần
- **Tự động tải ChromeDriver** phù hợp với Chrome version hiện tại
- **Retry logic thông minh** khi có lỗi
- **Tương thích với Chrome mới nhất** (140+)

### 🖥️ GUI Features
- **Giao diện đẹp và hiện đại** với tkinter
- **Real-time status** và thông tin profiles
- **Auto refresh** mỗi 3 giây
- **One-click operations** (tạo, mở, đóng, xóa)
- **Headless/GUI mode** dễ dàng chuyển đổi
- **Thread-safe** operations
- **Error handling** và notifications

## 📋 Yêu cầu

- Python 3.7+
- Google Chrome browser đã cài đặt
- Kết nối internet (để tải ChromeDriver)
- Windows/Linux/macOS

## 🔧 Cài đặt

1. **Clone repository:**
```bash
git clone <repository-url>
cd google-profile-manager
```

2. **Cài đặt dependencies:**
```bash
pip install -r requirements.txt
```

## 🚀 Cách sử dụng

### 🎯 Launcher (Khuyên dùng)
```bash
python launcher.py
```
Launcher sẽ hiển thị menu lựa chọn:
- 🖥️ **Giao diện GUI** - Giao diện đẹp, dễ sử dụng
- ⌨️ **Giao diện Console** - Menu text truyền thống

### 🖥️ Giao diện GUI
```bash
python gui_profile_manager.py
```

**Tính năng GUI:**
- 📋 **Danh sách profiles** với trạng thái real-time
- ➕ **Tạo profile mới**: Nhập tên → Click "Tạo Profile"
- 🚀 **Mở profile**: Double-click hoặc chọn profile → "Mở Profile"
  - **Headless mode**: Chạy ngầm không hiển thị cửa sổ
  - **GUI mode**: Hiển thị cửa sổ Chrome bình thường
- ⏹️ **Đóng profile**: Chọn profile đang chạy → "Đóng Profile"
- 🗑️ **Xóa profile**: Chọn profile → "Xóa Profile" (có xác nhận)
- 🔄 **Auto refresh**: Tự động cập nhật trạng thái
- ⚙️ **Settings**: Bật/tắt headless mode, auto refresh

### ⌨️ Giao diện Console
```bash
python main.py
```
- **Option 1**: Menu tương tác đầy đủ
- **Option 2**: Demo nhanh để test

## 🎨 Screenshots

### GUI Interface
```
┌─────────────────────────────────────────────────────────┐
│  🚀 Google Profile Manager                              │
│  Quản lý nhiều Chrome Profile dễ dàng                   │
├─────────────────┬───────────────────────────────────────┤
│ 🎮 Điều khiển    │ 📋 Danh sách Profiles                │
│                 │                                       │
│ ➕ Tạo Profile   │ Name      Status    Directory         │
│ [Profile Name]  │ profile1  🟢 Active  chrome_profiles/ │
│ [🔥 Tạo Profile] │ profile2  ⚪ Inactive chrome_profiles/ │
│                 │ profile3  🟢 Active  chrome_profiles/ │
│ 🎯 Thao tác      │                                       │
│ [🚀 Mở Profile]  │ ℹ️ Thông tin                          │
│ [🌐 Mở (GUI)]    │ Profile 'profile1' đã mở thành công! │
│ [⏹️ Đóng Profile] │ Chrome đang chạy...                   │
│ [🗑️ Xóa Profile] │                                       │
│ [🔄 Refresh]     │                                       │
│                 │                                       │
│ ⚙️ Cài đặt       │                                       │
│ ☑️ Chế độ Headless│                                       │
│ ☑️ Auto Refresh  │                                       │
└─────────────────┴───────────────────────────────────────┤
│ ✅ Sẵn sàng                    🌐 Chrome 140           │
└─────────────────────────────────────────────────────────┘
```

## 🔧 API Usage

```python
from google_profile_manager import GoogleProfileManager

# Khởi tạo manager
mgr = GoogleProfileManager()

# Tạo profile
mgr.create_profile("my_profile", "chrome_profiles/my_profile")

# Mở profile
mgr.open_profile("my_profile", headless=False)  # GUI mode
mgr.open_profile("my_profile", headless=True)   # Headless mode

# Lấy thông tin
profiles = mgr.get_all_profiles()
active = mgr.get_active_profiles()

# Đóng profile
mgr.close_profile("my_profile")

# Xóa profile
mgr.delete_profile("my_profile")

# Đóng tất cả
mgr.close_all_profiles()
```

## 🛠️ Troubleshooting

### Chrome không khởi động
```bash
# Kill tất cả Chrome processes
taskkill /f /im chrome.exe /t

# Hoặc trên Linux/Mac
pkill -f chrome
```

### ChromeDriver không tương thích
- Tool tự động tải ChromeDriver phù hợp với Chrome version
- Nếu vẫn lỗi, xóa folder `chrome_profiles` và chạy lại

### Lỗi permissions
- Chạy với quyền Administrator (Windows)
- Hoặc `sudo` (Linux/Mac)

## 📁 Cấu trúc Project

```
google-profile-manager/
├── launcher.py              # 🚀 Launcher chính
├── gui_profile_manager.py   # 🖥️ Giao diện GUI
├── google_profile_manager.py # 🔧 Core logic
├── main.py                  # ⌨️ Console interface
├── requirements.txt         # 📦 Dependencies
├── README.md               # 📖 Documentation
├── test_*.py               # 🧪 Test scripts
└── chrome_profiles/        # 📁 Profile data
    ├── chromedriver_140/   # ChromeDriver
    ├── profile1/           # User profiles
    ├── profile2/
    └── profiles_config.json
```

## 🎯 Use Cases

- **Web Development**: Test trên nhiều accounts
- **Social Media Management**: Quản lý nhiều tài khoản
- **Web Scraping**: Tránh detection với profiles khác nhau
- **Testing**: Test ứng dụng web với user khác nhau
- **Privacy**: Tách biệt browsing cho mục đích khác nhau

## 🔄 Updates

- ✅ **v1.0**: Core functionality
- ✅ **v2.0**: GUI interface
- ✅ **v2.1**: Auto ChromeDriver download
- ✅ **v2.2**: Chrome 140 support
- 🔄 **v3.0**: Plugin system (coming soon)

## 💡 Tips

1. **Sử dụng headless mode** cho automation
2. **GUI mode** để debug và development
3. **Auto refresh** để theo dõi real-time
4. **Kill Chrome processes** nếu gặp lỗi user data directory
5. **Backup profiles** quan trọng

## 🤝 Contributing

1. Fork the project
2. Create feature branch
3. Commit changes
4. Push to branch
5. Open Pull Request

## 📄 License

MIT License - xem file LICENSE để biết thêm chi tiết.

## 🙏 Acknowledgments

- Selenium WebDriver team
- Chrome for Testing team
- tkinter community

---
**Made with ❤️ for easy Chrome profile management**
