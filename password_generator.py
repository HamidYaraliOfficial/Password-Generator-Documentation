
import sys
import string
import random
import secrets
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLineEdit,
    QPushButton, QCheckBox, QSpinBox, QTextEdit, QLabel, QStyleFactory,
    QTabWidget, QGridLayout, QScrollArea, QMenuBar, QMenu, QFileDialog,
    QMessageBox, QComboBox
)
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QIcon, QPalette, QColor, QFont
import json
import datetime
from pathlib import Path

# Developed by Hamid Yarali
# GitHub: https://github.com/HamidYaraliOfficial
# Instagram: https://www.instagram.com/hamidyaraliofficial?igsh=MWpxZjhhMHZuNnlpYQ==
# Telegram: @Hamid_Yarali

class PasswordGenerator(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Password Generator")
        self.setGeometry(100, 100, 800, 600)
        self.setWindowIcon(QIcon('icon.ico'))  # Assuming an icon file exists
        
        # Language and theme settings
        self.current_lang = 'en'
        self.current_theme = 'Windows'
        self.password_history = []
        self.load_history()
        
        # Language dictionaries
        self.texts = {
            'en': {
                'title': 'Password Generator',
                'length_label': 'Password Length:',
                'uppercase_label': 'Include Uppercase Letters',
                'lowercase_label': 'Include Lowercase Letters',
                'digits_label': 'Include Digits',
                'symbols_label': 'Include Symbols',
                'generate_btn': 'Generate Password',
                'history_tab': 'Password History',
                'settings_tab': 'Settings',
                'language_label': 'Language:',
                'theme_label': 'Theme:',
                'clear_history': 'Clear History',
                'status_idle': 'Ready to generate password...',
                'status_generated': 'Password generated: {password}',
                'status_error': 'Error: {error}',
                'history_password': 'Password',
                'history_date': 'Date',
                'history_options': 'Options Used',
                'save_history': 'Save History to File',
                'apply': 'Apply',
                'file_menu': 'File',
                'exit_action': 'Exit',
                'about': 'About',
                'about_text': 'Password Generator\nVersion 1.0\nDeveloped by Hamid Yarali\nGitHub: https://github.com/HamidYaraliOfficial\nInstagram: https://www.instagram.com/hamidyaraliofficial\nTelegram: @Hamid_Yarali',
                'copy_btn': 'Copy to Clipboard',
                'no_options_error': 'At least one character type must be selected!',
                'strength_label': 'Password Strength:',
                'strength_weak': 'Weak',
                'strength_medium': 'Medium',
                'strength_strong': 'Strong'
            },
            'fa': {
                'title': 'تولیدکننده رمز عبور',
                'length_label': 'طول رمز عبور:',
                'uppercase_label': 'شامل حروف بزرگ',
                'lowercase_label': 'شامل حروف کوچک',
                'digits_label': 'شامل اعداد',
                'symbols_label': 'شامل نمادها',
                'generate_btn': 'تولید رمز عبور',
                'history_tab': 'تاریخچه رمزها',
                'settings_tab': 'تنظیمات',
                'language_label': 'زبان:',
                'theme_label': 'تم:',
                'clear_history': 'پاک کردن تاریخچه',
                'status_idle': 'آماده برای تولید رمز عبور...',
                'status_generated': 'رمز عبور تولید شد: {password}',
                'status_error': 'خطا: {error}',
                'history_password': 'رمز عبور',
                'history_date': 'تاریخ',
                'history_options': 'گزینه‌های استفاده‌شده',
                'save_history': 'ذخیره تاریخچه در فایل',
                'apply': 'اعمال',
                'file_menu': 'فایل',
                'exit_action': 'خروج',
                'about': 'درباره',
                'about_text': 'تولیدکننده رمز عبور\nنسخه 1.0\nتوسعه‌یافته توسط حمید یارعلی\nگیت‌هاب: https://github.com/HamidYaraliOfficial\nاینستاگرام: https://www.instagram.com/hamidyaraliofficial\nتلگرام: @Hamid_Yarali',
                'copy_btn': 'کپی به کلیپ‌بورد',
                'no_options_error': 'حداقل یک نوع کاراکتر باید انتخاب شود!',
                'strength_label': 'قدرت رمز عبور:',
                'strength_weak': 'ضعیف',
                'strength_medium': 'متوسط',
                'strength_strong': 'قوی'
            },
            'zh': {
                'title': '密码生成器',
                'length_label': '密码长度：',
                'uppercase_label': '包含大写字母',
                'lowercase_label': '包含小写字母',
                'digits_label': '包含数字',
                'symbols_label': '包含符号',
                'generate_btn': '生成密码',
                'history_tab': '密码历史',
                'settings_tab': '设置',
                'language_label': '语言：',
                'theme_label': '主题：',
                'clear_history': '清除历史记录',
                'status_idle': '准备生成密码...',
                'status_generated': '密码已生成：{password}',
                'status_error': '错误：{error}',
                'history_password': '密码',
                'history_date': '日期',
                'history_options': '使用的选项',
                'save_history': '将历史记录保存到文件',
                'apply': '应用',
                'file_menu': '文件',
                'exit_action': '退出',
                'about': '关于',
                'about_text': '密码生成器\n版本 1.0\n由 Hamid Yarali 开发\nGitHub: https://github.com/HamidYaraliOfficial\nInstagram: https://www.instagram.com/hamidyaraliofficial\nTelegram: @Hamid_Yarali',
                'copy_btn': '复制到剪贴板',
                'no_options_error': '必须至少选择一种字符类型！',
                'strength_label': '密码强度：',
                'strength_weak': '弱',
                'strength_medium': '中等',
                'strength_strong': '强'
            },
            'ru': {
                'title': 'Генератор паролей',
                'length_label': 'Длина пароля:',
                'uppercase_label': 'Включить заглавные буквы',
                'lowercase_label': 'Включить строчные буквы',
                'digits_label': 'Включить цифры',
                'symbols_label': 'Включить символы',
                'generate_btn': 'Сгенерировать пароль',
                'history_tab': 'История паролей',
                'settings_tab': 'Настройки',
                'language_label': 'Язык:',
                'theme_label': 'Тема:',
                'clear_history': 'Очистить историю',
                'status_idle': 'Готово к генерации пароля...',
                'status_generated': 'Пароль сгенерирован: {password}',
                'status_error': 'Ошибка: {error}',
                'history_password': 'Пароль',
                'history_date': 'Дата',
                'history_options': 'Использованные опции',
                'save_history': 'Сохранить историю в файл',
                'apply': 'Применить',
                'file_menu': 'Файл',
                'exit_action': 'Выход',
                'about': 'О программе',
                'about_text': 'Генератор паролей\nВерсия 1.0\nРазработано Hamid Yarali\nGitHub: https://github.com/HamidYaraliOfficial\nInstagram: https://www.instagram.com/hamidyaraliofficial\nTelegram: @Hamid_Yarali',
                'copy_btn': 'Копировать в буфер обмена',
                'no_options_error': 'Необходимо выбрать хотя бы один тип символов!',
                'strength_label': 'Сила пароля:',
                'strength_weak': 'Слабый',
                'strength_medium': 'Средний',
                'strength_strong': 'Сильный'
            }
        }

        # Theme dictionaries with improved contrast
        self.themes = {
            'Windows': {
                'background': QColor(245, 245, 245),  # Light gray
                'text': QColor(20, 20, 20),  # Near black
                'button': QColor(230, 230, 230),  # Light gray button
                'button_text': QColor(20, 20, 20),  # Near black
                'button_hover': QColor(200, 200, 200),  # Slightly darker gray
                'accent': QColor(0, 120, 212),  # Windows blue
                'border': QColor(180, 180, 180),  # Medium gray
                'header': QColor(220, 220, 220)  # Light gray header
            },
            'Dark': {
                'background': QColor(32, 32, 32),  # Dark gray
                'text': QColor(230, 230, 230),  # Light gray
                'button': QColor(50, 50, 50),  # Darker gray
                'button_text': QColor(230, 230, 230),  # Light gray
                'button_hover': QColor(70, 70, 70),  # Slightly lighter dark
                'accent': QColor(0, 120, 212),  # Blue accent
                'border': QColor(80, 80, 80),  # Dark gray border
                'header': QColor(40, 40, 40)  # Darker gray header
            },
            'Red': {
                'background': QColor(255, 235, 235),  # Light red
                'text': QColor(80, 0, 0),  # Dark red
                'button': QColor(255, 200, 200),  # Light red button
                'button_text': QColor(80, 0, 0),  # Dark red
                'button_hover': QColor(255, 180, 180),  # Slightly darker red
                'accent': QColor(200, 0, 0),  # Red accent
                'border': QColor(220, 150, 150),  # Medium red
                'header': QColor(255, 220, 220)  # Light red header
            },
            'Blue': {
                'background': QColor(235, 245, 255),  # Light blue
                'text': QColor(0, 0, 80),  # Dark blue
                'button': QColor(200, 220, 255),  # Light blue button
                'button_text': QColor(0, 0, 80),  # Dark blue
                'button_hover': QColor(180, 200, 255),  # Slightly darker blue
                'accent': QColor(0, 0, 200),  # Blue accent
                'border': QColor(150, 180, 220),  # Medium blue
                'header': QColor(220, 235, 255)  # Light blue header
            }
        }

        # Initialize UI
        self.init_ui()
        self.apply_theme(self.current_theme)
        self.update_texts()

    def init_ui(self):
        # Main widget and layout
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.main_layout = QVBoxLayout(self.central_widget)
        self.main_layout.setContentsMargins(20, 20, 20, 20)
        self.main_layout.setSpacing(15)

        # Menu bar
        self.menu_bar = QMenuBar()
        self.file_menu = QMenu(self.texts['en']['file_menu'])
        self.exit_action = self.file_menu.addAction(self.texts['en']['exit_action'])
        self.exit_action.triggered.connect(self.close)
        self.about_action = self.file_menu.addAction(self.texts['en']['about'])
        self.about_action.triggered.connect(self.show_about)
        self.menu_bar.addMenu(self.file_menu)
        self.main_layout.addWidget(self.menu_bar)

        # Tab widget
        self.tabs = QTabWidget()
        self.tabs.setStyleSheet("""
            QTabWidget::pane {
                border: 1px solid rgba(0, 0, 0, 0.1);
                border-radius: 8px;
                background: rgba(255, 255, 255, 0.95);
            }
            QTabBar::tab {
                padding: 10px 20px;
                margin-right: 5px;
                border-top-left-radius: 8px;
                border-top-right-radius: 8px;
                background: rgba(0, 0, 0, 0.05);
                color: black;
            }
            QTabBar::tab:selected {
                background: rgba(0, 120, 212, 0.3);
                font-weight: bold;
                color: black;
            }
        """)
        self.main_layout.addWidget(self.tabs)

        # Generator tab
        self.generator_tab = QWidget()
        self.generator_layout = QVBoxLayout(self.generator_tab)
        self.generator_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.generator_layout.setSpacing(10)

        # Password length
        self.length_label = QLabel()
        self.length_label.setFont(QFont("Segoe UI", 12))
        self.length_spin = QSpinBox()
        self.length_spin.setRange(4, 100)
        self.length_spin.setValue(12)
        self.length_spin.setFixedHeight(40)
        self.length_spin.setStyleSheet("""
            QSpinBox {
                border-radius: 8px;
                padding: 8px;
                font-size: 14px;
                border: 1px solid rgba(0, 0, 0, 0.2);
                background: rgba(255, 255, 255, 0.95);
                color: black;
            }
        """)

        # Character type options
        self.uppercase_check = QCheckBox()
        self.uppercase_check.setFont(QFont("Segoe UI", 12))
        self.uppercase_check.setChecked(True)
        self.lowercase_check = QCheckBox()
        self.lowercase_check.setFont(QFont("Segoe UI", 12))
        self.lowercase_check.setChecked(True)
        self.digits_check = QCheckBox()
        self.digits_check.setFont(QFont("Segoe UI", 12))
        self.digits_check.setChecked(True)
        self.symbols_check = QCheckBox()
        self.symbols_check.setFont(QFont("Segoe UI", 12))
        self.symbols_check.setChecked(True)

        # Password strength
        self.strength_label = QLabel()
        self.strength_label.setFont(QFont("Segoe UI", 12))
        self.strength_display = QLabel()
        self.strength_display.setFont(QFont("Segoe UI", 12))
        self.strength_display.setStyleSheet("color: black;")

        # Generate button
        self.generate_btn = QPushButton()
        self.generate_btn.setFixedHeight(50)
        self.generate_btn.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
        self.generate_btn.setStyleSheet("""
            QPushButton {
                border-radius: 10px;
                font-size: 16px;
                font-weight: bold;
                border: 1px solid rgba(0, 0, 0, 0.1);
                background: rgba(0, 120, 212, 0.8);
                color: white;
            }
            QPushButton:hover {
                background: rgba(0, 120, 212, 1.0);
            }
            QPushButton:disabled {
                background: rgba(0, 120, 212, 0.5);
                color: rgba(255, 255, 255, 0.7);
            }
        """)
        self.generate_btn.clicked.connect(self.generate_password)

        # Copy button
        self.copy_btn = QPushButton()
        self.copy_btn.setFixedHeight(40)
        self.copy_btn.setFont(QFont("Segoe UI", 12))
        self.copy_btn.setStyleSheet("""
            QPushButton {
                border-radius: 8px;
                font-size: 14px;
                border: 1px solid rgba(0, 0, 0, 0.1);
                background: rgba(0, 120, 212, 0.8);
                color: white;
            }
            QPushButton:hover {
                background: rgba(0, 120, 212, 1.0);
            }
        """)
        self.copy_btn.clicked.connect(self.copy_to_clipboard)

        # Password output
        self.password_output = QLineEdit()
        self.password_output.setReadOnly(True)
        self.password_output.setFixedHeight(40)
        self.password_output.setStyleSheet("""
            QLineEdit {
                border-radius: 8px;
                padding: 8px;
                font-size: 14px;
                border: 1px solid rgba(0, 0, 0, 0.2);
                background: rgba(255, 255, 255, 0.95);
                color: black;
            }
        """)

        # Status text
        self.status_text = QTextEdit()
        self.status_text.setReadOnly(True)
        self.status_text.setFixedHeight(120)
        self.status_text.setStyleSheet("""
            QTextEdit {
                border-radius: 8px;
                font-size: 14px;
                border: 1px solid rgba(0, 0, 0, 0.2);
                background: rgba(255, 255, 255, 0.95);
                color: black;
            }
        """)

        # Layout for generator tab
        options_layout = QVBoxLayout()
        options_layout.addWidget(self.uppercase_check)
        options_layout.addWidget(self.lowercase_check)
        options_layout.addWidget(self.digits_check)
        options_layout.addWidget(self.symbols_check)
        
        strength_layout = QHBoxLayout()
        strength_layout.addWidget(self.strength_label)
        strength_layout.addWidget(self.strength_display)
        
        password_layout = QHBoxLayout()
        password_layout.addWidget(self.password_output)
        password_layout.addWidget(self.copy_btn)
        
        self.generator_layout.addWidget(self.length_label)
        self.generator_layout.addWidget(self.length_spin)
        self.generator_layout.addLayout(options_layout)
        self.generator_layout.addLayout(strength_layout)
        self.generator_layout.addWidget(self.generate_btn)
        self.generator_layout.addLayout(password_layout)
        self.generator_layout.addWidget(self.status_text)

        # History tab
        self.history_tab = QWidget()
        self.history_layout = QVBoxLayout(self.history_tab)
        self.history_scroll = QScrollArea()
        self.history_scroll.setWidgetResizable(True)
        self.history_content = QWidget()
        self.history_grid = QGridLayout(self.history_content)
        self.history_grid.setSpacing(10)
        self.history_scroll.setWidget(self.history_content)
        self.history_scroll.setStyleSheet("""
            QScrollArea {
                border: 1px solid rgba(0, 0, 0, 0.1);
                border-radius: 8px;
                background: rgba(255, 255, 255, 0.95);
            }
        """)
        self.clear_history_btn = QPushButton()
        self.clear_history_btn.setFixedHeight(40)
        self.clear_history_btn.setFont(QFont("Segoe UI", 12))
        self.clear_history_btn.setStyleSheet("""
            QPushButton {
                border-radius: 8px;
                font-size: 14px;
                border: 1px solid rgba(0, 0, 0, 0.1);
                background: rgba(200, 0, 0, 0.8);
                color: white;
            }
            QPushButton:hover {
                background: rgba(200, 0, 0, 1.0);
            }
        """)
        self.clear_history_btn.clicked.connect(self.clear_history)
        self.save_history_btn = QPushButton()
        self.save_history_btn.setFixedHeight(40)
        self.save_history_btn.setFont(QFont("Segoe UI", 12))
        self.save_history_btn.setStyleSheet("""
            QPushButton {
                border-radius: 8px;
                font-size: 14px;
                border: 1px solid rgba(0, 0, 0, 0.1);
                background: rgba(0, 120, 212, 0.8);
                color: white;
            }
            QPushButton:hover {
                background: rgba(0, 120, 212, 1.0);
            }
        """)
        self.save_history_btn.clicked.connect(self.save_history_to_file)
        self.history_layout.addWidget(self.history_scroll)
        self.history_layout.addWidget(self.clear_history_btn)
        self.history_layout.addWidget(self.save_history_btn)

        # Settings tab
        self.settings_tab = QWidget()
        self.settings_layout = QVBoxLayout(self.settings_tab)
        self.settings_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.settings_layout.setSpacing(10)

        self.language_label = QLabel()
        self.language_label.setFont(QFont("Segoe UI", 12))
        self.language_combo = QComboBox()
        self.language_combo.addItems(['English', 'فارسی', '中文', 'Русский'])
        self.language_combo.setFixedHeight(40)
        self.language_combo.setStyleSheet("""
            QComboBox {
                border-radius: 8px;
                padding: 8px;
                font-size: 14px;
                border: 1px solid rgba(0, 0, 0, 0.2);
                background: rgba(255, 255, 255, 0.95);
                color: black;
            }
            QComboBox::drop-down {
                border: none;
            }
        """)
        self.language_combo.currentIndexChanged.connect(self.change_language)

        self.theme_label = QLabel()
        self.theme_label.setFont(QFont("Segoe UI", 12))
        self.theme_combo = QComboBox()
        self.theme_combo.addItems(['Windows', 'Dark', 'Red', 'Blue'])
        self.theme_combo.setFixedHeight(40)
        self.theme_combo.setStyleSheet("""
            QComboBox {
                border-radius: 8px;
                padding: 8px;
                font-size: 14px;
                border: 1px solid rgba(0, 0, 0, 0.2);
                background: rgba(255, 255, 255, 0.95);
                color: black;
            }
            QComboBox::drop-down {
                border: none;
            }
        """)
        self.theme_combo.currentIndexChanged.connect(self.change_theme)

        self.apply_btn = QPushButton()
        self.apply_btn.setFixedHeight(40)
        self.apply_btn.setFont(QFont("Segoe UI", 12))
        self.apply_btn.setStyleSheet("""
            QPushButton {
                border-radius: 8px;
                font-size: 14px;
                border: 1px solid rgba(0, 0, 0, 0.1);
                background: rgba(0, 120, 212, 0.8);
                color: white;
            }
            QPushButton:hover {
                background: rgba(0, 120, 212, 1.0);
            }
        """)
        self.apply_btn.clicked.connect(self.apply_settings)

        self.settings_layout.addWidget(self.language_label)
        self.settings_layout.addWidget(self.language_combo)
        self.settings_layout.addWidget(self.theme_label)
        self.settings_layout.addWidget(self.theme_combo)
        self.settings_layout.addWidget(self.apply_btn)
        self.settings_layout.addStretch()

        # Add tabs
        self.tabs.addTab(self.generator_tab, self.texts['en']['history_tab'])
        self.tabs.addTab(self.history_tab, self.texts['en']['history_tab'])
        self.tabs.addTab(self.settings_tab, self.texts['en']['settings_tab'])

        # Load history to UI
        self.update_history_ui()

    def apply_theme(self, theme_name):
        palette = QPalette()
        theme = self.themes.get(theme_name, self.themes['Windows'])
        palette.setColor(QPalette.ColorRole.Window, theme['background'])
        palette.setColor(QPalette.ColorRole.WindowText, theme['text'])
        palette.setColor(QPalette.ColorRole.Button, theme['button'])
        palette.setColor(QPalette.ColorRole.ButtonText, theme['button_text'])
        palette.setColor(QPalette.ColorRole.Highlight, theme['accent'])
        palette.setColor(QPalette.ColorRole.Base, theme['background'])
        palette.setColor(QPalette.ColorRole.AlternateBase, theme['header'])
        palette.setColor(QPalette.ColorRole.Text, theme['text'])
        self.setPalette(palette)
        self.setStyle(QStyleFactory.create('WindowsVista' if theme_name == 'Windows' else 'Fusion'))

    def update_texts(self):
        lang = self.current_lang
        self.setWindowTitle(self.texts[lang]['title'])
        self.length_label.setText(self.texts[lang]['length_label'])
        self.uppercase_check.setText(self.texts[lang]['uppercase_label'])
        self.lowercase_check.setText(self.texts[lang]['lowercase_label'])
        self.digits_check.setText(self.texts[lang]['digits_label'])
        self.symbols_check.setText(self.texts[lang]['symbols_label'])
        self.strength_label.setText(self.texts[lang]['strength_label'])
        self.generate_btn.setText(self.texts[lang]['generate_btn'])
        self.copy_btn.setText(self.texts[lang]['copy_btn'])
        self.status_text.setText(self.texts[lang]['status_idle'])
        self.clear_history_btn.setText(self.texts[lang]['clear_history'])
        self.save_history_btn.setText(self.texts[lang]['save_history'])
        self.language_label.setText(self.texts[lang]['language_label'])
        self.theme_label.setText(self.texts[lang]['theme_label'])
        self.apply_btn.setText(self.texts[lang]['apply'])
        self.file_menu.setTitle(self.texts[lang]['file_menu'])
        self.exit_action.setText(self.texts[lang]['exit_action'])
        self.about_action.setText(self.texts[lang]['about'])
        self.tabs.setTabText(0, self.texts[lang]['history_tab'])
        self.tabs.setTabText(1, self.texts[lang]['history_tab'])
        self.tabs.setTabText(2, self.texts[lang]['settings_tab'])
        
        # Set text alignment
        alignment = Qt.AlignmentFlag.AlignRight if lang == 'fa' else Qt.AlignmentFlag.AlignLeft
        self.length_label.setAlignment(alignment)
        self.strength_label.setAlignment(alignment)
        self.strength_display.setAlignment(alignment)
        self.uppercase_check.setLayoutDirection(Qt.LayoutDirection.RightToLeft if lang == 'fa' else Qt.LayoutDirection.LeftToRight)
        self.lowercase_check.setLayoutDirection(Qt.LayoutDirection.RightToLeft if lang == 'fa' else Qt.LayoutDirection.LeftToRight)
        self.digits_check.setLayoutDirection(Qt.LayoutDirection.RightToLeft if lang == 'fa' else Qt.LayoutDirection.LeftToRight)
        self.symbols_check.setLayoutDirection(Qt.LayoutDirection.RightToLeft if lang == 'fa' else Qt.LayoutDirection.LeftToRight)
        self.language_label.setAlignment(alignment)
        self.theme_label.setAlignment(alignment)

    def change_language(self, index):
        langs = ['en', 'fa', 'zh', 'ru']
        self.current_lang = langs[index]
        self.update_texts()
        self.update_history_ui()

    def change_theme(self, index):
        themes = ['Windows', 'Dark', 'Red', 'Blue']
        self.current_theme = themes[index]
        self.apply_theme(self.current_theme)

    def apply_settings(self):
        self.update_texts()
        self.apply_theme(self.current_theme)

    def show_about(self):
        QMessageBox.information(self, self.texts[self.current_lang]['about'], 
                               self.texts[self.current_lang]['about_text'])

    def evaluate_password_strength(self, password, use_uppercase, use_lowercase, use_digits, use_symbols):
        length = len(password)
        types_used = sum([use_uppercase, use_lowercase, use_digits, use_symbols])
        
        if length < 8 or types_used <= 1:
            return self.texts[self.current_lang]['strength_weak'], "color: red;"
        elif length < 12 or types_used <= 2:
            return self.texts[self.current_lang]['strength_medium'], "color: orange;"
        else:
            return self.texts[self.current_lang]['strength_strong'], "color: green;"

    def generate_password(self):
        length = self.length_spin.value()
        use_uppercase = self.uppercase_check.isChecked()
        use_lowercase = self.lowercase_check.isChecked()
        use_digits = self.digits_check.isChecked()
        use_symbols = self.symbols_check.isChecked()

        if not (use_uppercase or use_lowercase or use_digits or use_symbols):
            self.status_text.setText(self.texts[self.current_lang]['status_error'].format(error=self.texts[self.current_lang]['no_options_error']))
            return

        characters = ''
        if use_uppercase:
            characters += string.ascii_uppercase
        if use_lowercase:
            characters += string.ascii_lowercase
        if use_digits:
            characters += string.digits
        if use_symbols:
            characters += string.punctuation

        # Use secrets for secure random password generation
        password = ''.join(secrets.choice(characters) for _ in range(length))
        self.password_output.setText(password)
        
        # Evaluate password strength
        strength, style = self.evaluate_password_strength(password, use_uppercase, use_lowercase, use_digits, use_symbols)
        self.strength_display.setText(strength)
        self.strength_display.setStyleSheet(style)
        
        self.status_text.setText(self.texts[self.current_lang]['status_generated'].format(password=password))

        # Save to history
        options = []
        if use_uppercase:
            options.append("Uppercase")
        if use_lowercase:
            options.append("Lowercase")
        if use_digits:
            options.append("Digits")
        if use_symbols:
            options.append("Symbols")
        self.add_to_history(password, ', '.join(options))

    def copy_to_clipboard(self):
        password = self.password_output.text()
        if password:
            QApplication.clipboard().setText(password)
            self.status_text.setText(self.texts[self.current_lang]['status_generated'].format(password=password + " (Copied to clipboard)"))

    def add_to_history(self, password, options):
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.password_history.append({
            'password': password,
            'date': timestamp,
            'options': options
        })
        self.save_history()
        self.update_history_ui()

    def save_history(self):
        with open('password_history.json', 'w', encoding='utf-8') as f:
            json.dump(self.password_history, f, ensure_ascii=False, indent=4)

    def load_history(self):
        try:
            with open('password_history.json', 'r', encoding='utf-8') as f:
                self.password_history = json.load(f)
        except FileNotFoundError:
            self.password_history = []

    def save_history_to_file(self):
        file_path, _ = QFileDialog.getSaveFileName(self, self.texts[self.current_lang]['save_history'], "", "JSON Files (*.json)")
        if file_path:
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(self.password_history, f, ensure_ascii=False, indent=4)
            self.status_text.setText(self.texts[self.current_lang]['status_generated'].format(password="History saved to file"))

    def update_history_ui(self):
        # Clear existing widgets
        for i in reversed(range(self.history_grid.count())):
            self.history_grid.itemAt(i).widget().setParent(None)

        # Add headers
        headers = [
            self.texts[self.current_lang]['history_password'],
            self.texts[self.current_lang]['history_date'],
            self.texts[self.current_lang]['history_options']
        ]
        for col, header in enumerate(headers):
            label = QLabel(header)
            label.setStyleSheet("font-weight: bold; font-size: 14px; padding: 5px; color: black;")
            label.setAlignment(Qt.AlignmentFlag.AlignRight if self.current_lang == 'fa' else Qt.AlignmentFlag.AlignLeft)
            self.history_grid.addWidget(label, 0, col)

        # Add history items
        for row, item in enumerate(self.password_history, 1):
            password_label = QLabel(item['password'])
            date_label = QLabel(item['date'])
            options_label = QLabel(item['options'])
            
            for label in [password_label, date_label, options_label]:
                label.setStyleSheet("font-size: 12px; padding: 5px; border-bottom: 1px solid rgba(0, 0, 0, 0.1); color: black;")
                label.setWordWrap(True)
                label.setAlignment(Qt.AlignmentFlag.AlignRight if self.current_lang == 'fa' else Qt.AlignmentFlag.AlignLeft)
            
            self.history_grid.addWidget(password_label, row, 0)
            self.history_grid.addWidget(date_label, row, 1)
            self.history_grid.addWidget(options_label, row, 2)

    def clear_history(self):
        self.password_history = []
        self.save_history()
        self.update_history_ui()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    app.setStyle('Windows')
    window = PasswordGenerator()
    window.show()
    sys.exit(app.exec())
