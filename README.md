# Password Generator Documentation

## Persian (فارسی)

### معرفی پروژه
این پروژه یک اپلیکیشن تولیدکننده رمز عبور امن است که با استفاده از پایتون و کتابخانه PyQt6 برای رابط گرافیکی توسعه یافته است. این برنامه امکان تولید رمزهای عبور تصادفی با طول و کاراکترهای دلخواه (حروف بزرگ، حروف کوچک، اعداد و نمادها) را فراهم می‌کند. رابط کاربری حرفه‌ای با الهام از ویندوز 11 طراحی شده و از چهار تم (ویندوز، تاریک، قرمز و آبی) و چهار زبان (فارسی، انگلیسی، چینی و روسی) پشتیبانی می‌کند. این اپلیکیشن قابلیت‌هایی مانند نمایش قدرت رمز عبور، تاریخچه رمزها و ذخیره‌سازی تاریخچه را ارائه می‌دهد.

### ویژگی‌ها
- **تولید رمز عبور امن**: تولید رمزهای تصادفی با استفاده از کتابخانه `secrets` برای امنیت بالا.
- **انتخاب نوع کاراکتر**: پشتیبانی از حروف بزرگ، حروف کوچک، اعداد و نمادها.
- **رابط کاربری چندزبانه**: پشتیبانی از زبان‌های فارسی، انگلیسی، چینی و روسی با چیدمان راست‌چین و چپ‌چین.
- **تم‌های متنوع**: شامل تم‌های ویندوز 11، تاریک، قرمز و آبی با طراحی مدرن.
- **نمایش قدرت رمز**: ارزیابی و نمایش قدرت رمز عبور (ضعیف، متوسط، قوی).
- **تاریخچه رمزها**: ذخیره و نمایش تاریخچه رمزهای تولیدشده با جزئیات (رمز، تاریخ، گزینه‌های استفاده‌شده).
- **ذخیره‌سازی تاریخچه**: امکان ذخیره تاریخچه رمزها در فایل JSON.
- **طراحی حرفه‌ای**: رابط کاربری مشابه ویندوز 11 با انیمیشن‌ها و افکت‌های بصری جذاب.

### پیش‌نیازها
- پایتون 3.8 یا بالاتر
- کتابخانه‌های مورد نیاز:
  - PyQt6 (`pip install PyQt6`)
- سیستم‌عامل: ویندوز یا لینوکس
- فایل آیکون (اختیاری): `icon.ico` برای نمایش در نوار عنوان

### نصب و راه‌اندازی
1. فایل `password_generator.py` را در یک پوشه ذخیره کنید.
2. کتابخانه مورد نیاز را نصب کنید:
   ```bash
   pip install PyQt6
   ```
3. فایل را اجرا کنید:
   ```bash
   python password_generator.py
   ```
4. در رابط کاربری، طول رمز و نوع کاراکترها را انتخاب کنید و دکمه تولید را فشار دهید.

### ساختار فایل‌ها
- `password_generator.py`: فایل اصلی حاوی کد پایتون و رابط گرافیکی.
- `password_history.json`: فایل ذخیره‌سازی تاریخچه رمزها (به‌صورت خودکار ایجاد می‌شود).
- `icon.ico` (اختیاری): فایل آیکون برنامه برای نمایش در نوار عنوان.

### توسعه‌دهنده
توسعه‌یافته توسط حمید یارعلی  
- گیت‌هاب: [HamidYaraliOfficial](https://github.com/HamidYaraliOfficial)  
- اینستاگرام: [hamidyaraliofficial](https://www.instagram.com/hamidyaraliofficial?igsh=MWpxZjhhMHZuNnlpYQ==)  
- تلگرام: [@Hamid_Yarali](https://t.me/Hamid_Yarali)

---

## English

### Project Overview
This project is a secure password generator application developed using Python and the PyQt6 library for its graphical user interface. It allows users to generate random passwords with customizable length and character types (uppercase, lowercase, digits, and symbols). The application features a professional Windows 11-inspired interface, supports four themes (Windows, Dark, Red, and Blue), and four languages (Persian, English, Chinese, and Russian). It includes functionalities such as password strength evaluation, password history, and history export to JSON.

### Features
- **Secure Password Generation**: Generates random passwords using the `secrets` library for high security.
- **Character Type Selection**: Supports uppercase letters, lowercase letters, digits, and symbols.
- **Multilingual Interface**: Supports Persian, English, Chinese, and Russian with proper right-to-left and left-to-right layouts.
- **Multiple Themes**: Includes Windows 11, Dark, Red, and Blue themes with a modern design.
- **Password Strength Display**: Evaluates and displays password strength (Weak, Medium, Strong).
- **Password History**: Stores and displays the history of generated passwords with details (password, date, options used).
- **History Export**: Allows saving password history to a JSON file.
- **Professional Design**: Windows 11-inspired interface with smooth animations and visual effects.

### Requirements
- Python 3.8 or higher
- Required libraries:
  - PyQt6 (`pip install PyQt6`)
- Operating System: Windows or Linux
- Icon file (optional): `icon.ico` for the title bar

### Installation and Setup
1. Save the `password_generator.py` file in a directory.
2. Install the required library:
   ```bash
   pip install PyQt6
   ```
3. Run the file:
   ```bash
   python password_generator.py
   ```
4. In the interface, select password length and character types, then click the generate button.

### File Structure
- `password_generator.py`: Main file containing the Python code and GUI.
- `password_history.json`: File for storing password history (automatically created).
- `icon.ico` (optional): Application icon file for the title bar.

### Developer
Developed by Hamid Yarali  
- GitHub: [HamidYaraliOfficial](https://github.com/HamidYaraliOfficial)  
- Instagram: [hamidyaraliofficial](https://www.instagram.com/hamidyaraliofficial?igsh=MWpxZjhhMHZuNnlpYQ==)  
- Telegram: [@Hamid_Yarali](https://t.me/Hamid_Yarali)

---

## Chinese (中文)

### 项目简介
该项目是一个安全的密码生成器应用程序，使用 Python 和 PyQt6 库开发，具备图形用户界面。用户可以生成具有自定义长度和字符类型（大写字母、小写字母、数字和符号）的随机密码。该应用程序采用灵感来源于 Windows 11 的专业界面，支持四种主题（Windows、暗色、红色和蓝色）和四种语言（波斯语、英语、中文和俄语）。其功能包括密码强度评估、密码历史记录和历史记录导出到 JSON 文件。

### 功能
- **安全密码生成**：使用 `secrets` 库生成高安全性的随机密码。
- **字符类型选择**：支持大写字母、小写字母、数字和符号。
- **多语言界面**：支持波斯语、英语、中文和俄语，适配右到左和左到右布局。
- **多种主题**：包括 Windows 11、暗色、红色和蓝色主题，设计现代。
- **密码强度显示**：评估并显示密码强度（弱、中等、强）。
- **密码历史**：存储并显示生成的密码历史，包含详细信息（密码、日期、使用的选项）。
- **历史记录导出**：支持将密码历史保存到 JSON 文件。
- **专业设计**：灵感来源于 Windows 11 的界面，带有流畅的动画和视觉效果。

### 要求
- Python 3.8 或更高版本
- 所需库：
  - PyQt6 (`pip install PyQt6`)
- 操作系统：Windows 或 Linux
- 图标文件（可选）：`icon.ico` 用于标题栏

### 安装和设置
1. 将 `password_generator.py` 文件保存在一个目录中。
2. 安装所需库：
   ```bash
   pip install PyQt6
   ```
3. 运行文件：
   ```bash
   python password_generator.py
   ```
4. 在界面中选择密码长度和字符类型，然后点击生成按钮。

### 文件结构
- `password_generator.py`：包含 Python 代码和图形用户界面的主文件。
- `password_history.json`：用于存储密码历史的文件（自动创建）。
- `icon.ico`（可选）：应用程序标题栏的图标文件。

### 开发者
由 Hamid Yarali 开发  
- GitHub: [HamidYaraliOfficial](https://github.com/HamidYaraliOfficial)  
- Instagram: [hamidyaraliofficial](https://www.instagram.com/hamidyaraliofficial?igsh=MWpxZjhhMHZuNnlpYQ==)  
- Telegram: [@Hamid_Yarali](https://t.me/Hamid_Yarali)